"""Cliente leve (apenas stdlib HTTPS) para Supabase Auth + PostgREST.

Usa exclusivamente a chave publicável (`sb_publishable_...`) junto com o JWT
de sessão do usuário autenticado, respeitando integralmente o Row-Level Security (RLS).
"""

from __future__ import annotations

import json
from typing import Any
from urllib import error as urlerror
from urllib import parse as urlparse
from urllib import request as urlrequest


class SupabaseError(RuntimeError):
    """Erro amigável de autenticação ou comunicação com o Supabase."""

    def __init__(self, message: str, status_code: int | None = None) -> None:
        super().__init__(message)
        self.status_code = status_code


def _traduzir_erro_auth(msg: str) -> str:
    low = (msg or "").lower()
    if "invalid login credentials" in low:
        return "E-mail ou senha incorretos."
    if "email not confirmed" in low:
        return "Confirme seu e-mail pelo link enviado pelo Supabase antes de entrar."
    if "user already registered" in low or "already been registered" in low:
        return "Este e-mail já está cadastrado. Use a aba Entrar."
    if "password should be at least" in low:
        return "A senha precisa ter pelo menos 6 caracteres."
    if "unable to validate email address" in low or "invalid email" in low:
        return "Digite um endereço de e-mail válido."
    if "rate limit" in low or "too many requests" in low:
        return "Muitas tentativas em sequência. Aguarde um instante e tente novamente."
    return msg or "Não foi possível concluir a operação no Supabase."


def _extrair_mensagem_erro(raw_body: str, fallback: str) -> str:
    if not raw_body:
        return fallback
    try:
        payload = json.loads(raw_body)
    except ValueError:
        return raw_body[:240]
    if isinstance(payload, dict):
        for chave in ("msg", "error_description", "message", "error", "details"):
            val = payload.get(chave)
            if isinstance(val, str) and val.strip():
                return val.strip()
    return fallback


def _http_json(
    method: str,
    full_url: str,
    headers: dict[str, str],
    body: Any | None = None,
    timeout: int = 15,
) -> tuple[int, Any]:
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = urlrequest.Request(full_url, data=data, headers=headers, method=method.upper())
    try:
        with urlrequest.urlopen(req, timeout=timeout) as resp:
            status = int(resp.status)
            raw = resp.read().decode("utf-8")
            if not raw:
                return status, None
            return status, json.loads(raw)
    except urlerror.HTTPError as exc:
        raw = ""
        try:
            raw = exc.read().decode("utf-8", errors="replace")
        except Exception:
            pass
        msg = _extrair_mensagem_erro(raw, f"Erro HTTP {exc.code} no Supabase.")
        raise SupabaseError(msg, status_code=int(exc.code)) from exc
    except urlerror.URLError as exc:
        raise SupabaseError(
            "Não foi possível conectar ao Supabase. Verifique sua conexão com a internet."
        ) from exc


def _base_url(url: str) -> str:
    return (url or "").strip().rstrip("/")


def sign_up(url: str, api_key: str, email: str, password: str) -> dict[str, Any]:
    """Cria uma nova conta via Supabase Auth.

    Retorna um dict com `session` (dict pronto para uso se já autenticado, ou None
    quando o projeto exige confirmação por e-mail) e `email_confirmation_required`.
    """
    endpoint = f"{_base_url(url)}/auth/v1/signup"
    headers = {
        "apikey": api_key,
        "Content-Type": "application/json",
    }
    try:
        _, payload = _http_json(
            "POST",
            endpoint,
            headers=headers,
            body={"email": email.strip().lower(), "password": password},
        )
    except SupabaseError as exc:
        raise SupabaseError(_traduzir_erro_auth(str(exc)), status_code=exc.status_code) from exc

    access_token = payload.get("access_token") if isinstance(payload, dict) else None
    if access_token:
        user = payload.get("user") or {}
        return {
            "session": {
                "url": _base_url(url),
                "api_key": api_key,
                "access_token": access_token,
                "refresh_token": payload.get("refresh_token", ""),
                "user_id": user.get("id", ""),
                "user_email": user.get("email", email.strip().lower()),
            },
            "email_confirmation_required": False,
        }

    return {
        "session": None,
        "email_confirmation_required": True,
    }


def sign_in(url: str, api_key: str, email: str, password: str) -> dict[str, Any]:
    """Autentica um usuário existente com e-mail e senha."""
    endpoint = f"{_base_url(url)}/auth/v1/token?grant_type=password"
    headers = {
        "apikey": api_key,
        "Content-Type": "application/json",
    }
    try:
        _, payload = _http_json(
            "POST",
            endpoint,
            headers=headers,
            body={"email": email.strip().lower(), "password": password},
        )
    except SupabaseError as exc:
        raise SupabaseError(_traduzir_erro_auth(str(exc)), status_code=exc.status_code) from exc

    user = (payload or {}).get("user") or {}
    access_token = (payload or {}).get("access_token")
    if not access_token:
        raise SupabaseError("Resposta de autenticação inválida do Supabase.")

    return {
        "url": _base_url(url),
        "api_key": api_key,
        "access_token": access_token,
        "refresh_token": payload.get("refresh_token", ""),
        "user_id": user.get("id", ""),
        "user_email": user.get("email", email.strip().lower()),
    }


def refresh_session(session: dict[str, Any]) -> dict[str, Any]:
    """Renova o access_token usando o refresh_token da sessão atual."""
    refresh_token = session.get("refresh_token")
    if not refresh_token:
        raise SupabaseError("Sessão expirada. Faça login novamente.", status_code=401)

    endpoint = f"{_base_url(session['url'])}/auth/v1/token?grant_type=refresh_token"
    headers = {
        "apikey": session["api_key"],
        "Content-Type": "application/json",
    }
    try:
        _, payload = _http_json(
            "POST",
            endpoint,
            headers=headers,
            body={"refresh_token": refresh_token},
        )
    except SupabaseError as exc:
        raise SupabaseError("Sessão expirada. Faça login novamente.", status_code=401) from exc

    access_token = (payload or {}).get("access_token")
    if not access_token:
        raise SupabaseError("Sessão expirada. Faça login novamente.", status_code=401)

    session["access_token"] = access_token
    if payload.get("refresh_token"):
        session["refresh_token"] = payload["refresh_token"]
    return session


def sign_out(session: dict[str, Any]) -> None:
    """Encerra a sessão no Supabase Auth (melhor esforço)."""
    try:
        endpoint = f"{_base_url(session['url'])}/auth/v1/logout"
        headers = {
            "apikey": session["api_key"],
            "Authorization": f"Bearer {session['access_token']}",
        }
        _http_json("POST", endpoint, headers=headers)
    except SupabaseError:
        pass


def rest_request(
    session: dict[str, Any],
    method: str,
    table: str,
    params: dict[str, str] | list[tuple[str, str]] | None = None,
    body: Any | None = None,
    prefer: str | None = None,
) -> Any:
    """Executa uma requisição autenticada no PostgREST com renovação automática de token."""
    query = ""
    if params:
        query = "?" + urlparse.urlencode(params, safe=".,()*:")
    full_url = f"{_base_url(session['url'])}/rest/v1/{table}{query}"

    def _call() -> Any:
        headers = {
            "apikey": session["api_key"],
            "Authorization": f"Bearer {session['access_token']}",
            "Content-Type": "application/json",
        }
        if prefer:
            headers["Prefer"] = prefer
        _, payload = _http_json(method, full_url, headers=headers, body=body)
        return payload

    try:
        return _call()
    except SupabaseError as exc:
        if exc.status_code == 401 and session.get("refresh_token"):
            refresh_session(session)
            return _call()
        raise
