"""Aplicativo web gamificado de foco, revisões e consistência nos estudos para PC-SP."""

from __future__ import annotations

from datetime import date
import importlib
import os
import time
from typing import Any

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

import arena_gamificada as arena
import banco_questoes as bq
import database as db
import flashcards_pcsp as fc
import mascote
import prova_escrita as pe
import sala_de_aula as sala
import simulado_geral as sg
import supabase_client as sb
import trilhas_pcsp as tr

# Auto-cura de cache de módulos no hot-reload do Streamlit Cloud
if not hasattr(sb, "invalidar_cache"):
    sb = importlib.reload(sb)
if not hasattr(db, "EDITAL_PCSP_TOPICOS") or not hasattr(db, "enfileirar_questao_revisao"):
    db = importlib.reload(db)
if not hasattr(mascote, "render_som_alerta_html"):
    mascote = importlib.reload(mascote)
if not hasattr(bq, "QUESTOES_LEI_SECA"):
    bq = importlib.reload(bq)
if not hasattr(tr, "MARCOS_PREMIOS_TRILHAS"):
    tr = importlib.reload(tr)
if not hasattr(arena, "sortear_desafio_por_aula"):
    arena = importlib.reload(arena)
    arena = importlib.reload(arena)
if not hasattr(sala, "calcular_resumo_sala"):
    sala = importlib.reload(sala)

render_inspetor_caramelo_html = mascote.render_inspetor_caramelo_html
render_som_alerta_html = mascote.render_som_alerta_html

st.set_page_config(
    page_title="Delegacia do XP | Operação PC-SP",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CUSTOM_CSS = """
<style>
    .block-container {
        padding-top: 4.25rem;
        padding-bottom: 2.5rem;
        max-width: 1200px;
    }

    @keyframes shimmerBar {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }
    @keyframes timerGlow {
        0%, 100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.25); border-color: #22C55E; }
        50% { box-shadow: 0 0 24px 2px rgba(34, 197, 94, 0.45); border-color: #4ADE80; }
    }
    @keyframes breakGlow {
        0%, 100% { box-shadow: 0 0 0 0 rgba(56, 189, 248, 0.22); border-color: #38BDF8; }
        50% { box-shadow: 0 0 22px 2px rgba(56, 189, 248, 0.42); border-color: #7DD3FC; }
    }
    @keyframes popIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }
    @keyframes arenaSlideIn {
        from { opacity: 0; transform: translateX(18px) scale(0.985); }
        to { opacity: 1; transform: translateX(0) scale(1); }
    }
    @keyframes arenaWinPulse {
        0% { transform: scale(0.98); box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.55); }
        50% { transform: scale(1.01); box-shadow: 0 0 26px 4px rgba(34, 197, 94, 0.45); }
        100% { transform: scale(1); box-shadow: 0 0 12px 1px rgba(34, 197, 94, 0.22); }
    }
    @keyframes arenaShake {
        0%, 100% { transform: translateX(0); }
        20% { transform: translateX(-8px); }
        40% { transform: translateX(8px); }
        60% { transform: translateX(-5px); }
        80% { transform: translateX(5px); }
    }
    @keyframes comboFire {
        0%, 100% { transform: scale(1); box-shadow: 0 0 0 0 rgba(249, 115, 22, 0.45); }
        50% { transform: scale(1.06); box-shadow: 0 0 16px 2px rgba(250, 204, 21, 0.55); }
    }
    .arena-hud {
        background: linear-gradient(135deg, #101A2E 0%, #172542 100%);
        border: 1px solid #2C3E61;
        border-radius: 16px;
        padding: 0.9rem 1.2rem;
        margin-bottom: 0.9rem;
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 0.6rem;
    }
    .arena-combo-hot {
        animation: comboFire 1.3s ease-in-out infinite;
        border-color: #FACC15 !important;
        color: #FDE047 !important;
    }
    .arena-card {
        background: linear-gradient(145deg, #131A2A 0%, #0F172A 100%);
        border: 1px solid #26344D;
        border-radius: 16px;
        padding: 1.25rem 1.35rem;
        margin: 0.6rem 0 0.9rem 0;
        animation: arenaSlideIn 0.35s ease-out;
    }
    .arena-win {
        border: 2px solid #22C55E;
        background: linear-gradient(145deg, rgba(34, 197, 94, 0.16), #131A2A);
        animation: arenaWinPulse 0.6s ease-out;
    }
    .arena-loss {
        border: 2px solid #EF4444;
        background: linear-gradient(145deg, rgba(239, 68, 68, 0.15), #131A2A);
        animation: arenaShake 0.45s ease-in-out;
    }

    /* HUD Principal Gamificado */
    .hud-banner {
        background: linear-gradient(135deg, #111827 0%, #162238 60%, #131A2A 100%);
        border: 1px solid #24324B;
        border-radius: 18px;
        padding: 1.15rem 1.4rem;
        margin-bottom: 1.25rem;
        animation: popIn 0.35s ease-out;
    }
    .hero-title {
        font-size: 1.65rem;
        font-weight: 800;
        line-height: 1.25;
        letter-spacing: -0.02em;
        color: #F8FAFC;
        margin: 0;
    }
    .speech-bubble {
        position: relative;
        background: #0B1220;
        border: 1px solid #2B3B58;
        border-radius: 14px;
        padding: 0.75rem 1rem;
        margin-top: 0.55rem;
        color: #E2E8F0;
        font-size: 0.94rem;
        line-height: 1.4;
    }
    .speech-author {
        font-size: 0.75rem;
        font-weight: 700;
        color: #FACC15;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.2rem;
    }
    .pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.5rem;
        margin-top: 0.75rem;
    }
    .game-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.28rem 0.72rem;
        border-radius: 999px;
        font-size: 0.82rem;
        font-weight: 700;
        border: 1px solid #2D3D5A;
        background: rgba(15, 23, 42, 0.85);
        color: #F8FAFC;
    }
    .pill-xp { border-color: rgba(250, 204, 21, 0.45); color: #FDE047; }
    .pill-coin { border-color: rgba(245, 158, 11, 0.55); color: #FBBF24; }
    .pill-streak { border-color: rgba(249, 115, 22, 0.5); color: #FB923C; }
    .pill-shield { border-color: rgba(56, 189, 248, 0.5); color: #38BDF8; }
    .pill-rank { border-color: rgba(125, 211, 252, 0.45); color: #7DD3FC; }
    .pill-medal { border-color: rgba(34, 197, 94, 0.45); color: #4ADE80; }

    .xp-track {
        width: 100%;
        height: 12px;
        background: #0B1220;
        border-radius: 999px;
        overflow: hidden;
        border: 1px solid #26344D;
        margin-top: 0.65rem;
    }
    .xp-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #22C55E 0%, #38BDF8 50%, #FACC15 100%);
        background-size: 200% 100%;
        animation: shimmerBar 3.5s linear infinite;
        transition: width 0.5s ease;
    }
    .xp-caption {
        font-size: 0.78rem;
        color: #94A3B8;
        margin-top: 0.25rem;
        display: flex;
        justify-content: space-between;
    }

    /* Cards */
    .quest-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 0.85rem 1rem;
        animation: popIn 0.35s ease-out;
    }
    .quest-done {
        border-color: rgba(34, 197, 94, 0.55);
        background: linear-gradient(145deg, rgba(34, 197, 94, 0.12), #131A2A);
    }
    .quest-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 700;
        color: #F8FAFC;
        font-size: 0.94rem;
    }
    .quest-xp {
        font-size: 0.75rem;
        font-weight: 700;
        color: #FACC15;
    }
    .quest-desc {
        font-size: 0.82rem;
        color: #94A3B8;
        margin: 0.25rem 0 0.45rem 0;
    }

    .rec-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 1rem 1.1rem;
        height: 100%;
        animation: popIn 0.35s ease-out;
    }
    .rec-high { border-left: 4px solid #EF4444; }
    .rec-med  { border-left: 4px solid #F59E0B; }
    .rec-low  { border-left: 4px solid #22C55E; }
    .rec-rank {
        font-size: 0.76rem;
        font-weight: 700;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .rec-title {
        font-size: 1.06rem;
        font-weight: 700;
        color: #F8FAFC;
        margin: 0.2rem 0 0.35rem 0;
    }
    .rec-stats {
        font-size: 0.82rem;
        color: #CBD5E1;
        margin-bottom: 0.45rem;
    }
    .rec-action {
        font-size: 0.84rem;
        color: #94A3B8;
        line-height: 1.35;
    }

    .rev-card, .err-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 0.75rem 1rem;
        margin-bottom: 0.45rem;
    }
    .rev-late { border-left: 4px solid #EF4444; }
    .rev-today { border-left: 4px solid #F59E0B; }
    .err-done { opacity: 0.62; border-left: 4px solid #22C55E; }
    .err-open { border-left: 4px solid #38BDF8; }

    .shop-card {
        background: #131A2A;
        border: 1px solid #24324B;
        border-radius: 14px;
        padding: 0.95rem 0.9rem;
        text-align: center;
        min-height: 170px;
        margin-bottom: 0.5rem;
    }
    .shop-equipped {
        border-color: rgba(250, 204, 21, 0.7);
        background: linear-gradient(145deg, rgba(250, 204, 21, 0.14), #131A2A);
    }

    /* Card do Chefão Semanal */
    .boss-card {
        background: linear-gradient(135deg, #1A1025 0%, #1E142D 55%, #131A2A 100%);
        border: 1px solid rgba(239, 68, 68, 0.45);
        border-radius: 16px;
        padding: 1rem 1.25rem;
        margin-bottom: 1.1rem;
        animation: popIn 0.35s ease-out;
    }
    .boss-defeated {
        border-color: rgba(250, 204, 21, 0.75);
        background: linear-gradient(135deg, #17251A 0%, #1F291A 55%, #131A2A 100%);
    }
    .boss-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        flex-wrap: wrap;
        gap: 0.5rem;
    }
    .boss-title {
        font-size: 1.12rem;
        font-weight: 800;
        color: #F8FAFC;
    }
    .boss-quote {
        font-size: 0.84rem;
        color: #CBD5E1;
        font-style: italic;
        margin: 0.25rem 0 0.6rem 0;
    }
    .hp-track {
        width: 100%;
        height: 14px;
        background: #0B1220;
        border-radius: 999px;
        overflow: hidden;
        border: 1px solid #334155;
    }
    .hp-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #EF4444 0%, #F97316 60%, #FACC15 100%);
        transition: width 0.5s ease;
    }
    .hp-fill-dead {
        background: linear-gradient(90deg, #22C55E 0%, #4ADE80 50%, #FACC15 100%);
    }
    .boss-meta {
        display: flex;
        justify-content: space-between;
        flex-wrap: wrap;
        gap: 0.5rem;
        font-size: 0.8rem;
        color: #94A3B8;
        margin-top: 0.4rem;
    }

    .medal-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 14px;
        padding: 1rem;
        text-align: center;
        min-height: 150px;
        animation: popIn 0.35s ease-out;
    }
    .medal-unlocked {
        border: 1px solid rgba(250, 204, 21, 0.55);
        background: linear-gradient(145deg, rgba(250, 204, 21, 0.12), #131A2A);
        box-shadow: 0 4px 18px rgba(250, 204, 21, 0.08);
    }
    .medal-locked {
        opacity: 0.48;
        filter: grayscale(0.8);
    }
    .medal-icon { font-size: 2.1rem; margin-bottom: 0.35rem; }
    .medal-name { font-weight: 700; color: #F8FAFC; font-size: 0.95rem; }
    .medal-desc { font-size: 0.8rem; color: #94A3B8; margin-top: 0.25rem; }
    .medal-tag {
        display: inline-block;
        margin-top: 0.5rem;
        padding: 0.15rem 0.55rem;
        border-radius: 999px;
        font-size: 0.7rem;
        font-weight: 700;
    }
    .tag-ok { background: rgba(34, 197, 94, 0.2); color: #4ADE80; }
    .tag-gold { background: rgba(250, 204, 21, 0.22); color: #FDE047; }
    .tag-lock { background: rgba(148, 163, 184, 0.15); color: #94A3B8; }

    /* Timer Card */
    .timer-card {
        background: linear-gradient(145deg, #131A2A 0%, #0F172A 100%);
        border: 1px solid #1E293B;
        border-radius: 16px;
        padding: 1.6rem 1.5rem;
        text-align: center;
        margin: 0.75rem 0 1.25rem 0;
    }
    .timer-running { animation: timerGlow 2.4s ease-in-out infinite; }
    .timer-break-running { animation: breakGlow 2.4s ease-in-out infinite; }
    .timer-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.65rem;
    }
    .badge-normal {
        background-color: rgba(34, 197, 94, 0.15);
        color: #4ADE80;
        border: 1px solid rgba(34, 197, 94, 0.35);
    }
    .badge-resgate {
        background-color: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        border: 1px solid rgba(245, 158, 11, 0.35);
    }
    .badge-pausa {
        background-color: rgba(56, 189, 248, 0.16);
        color: #7DD3FC;
        border: 1px solid rgba(56, 189, 248, 0.4);
    }
    .timer-digits {
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 4.5rem;
        font-weight: 800;
        line-height: 1.05;
        color: #F8FAFC;
        margin: 0.2rem 0;
    }
    .timer-meta {
        color: #94A3B8;
        font-size: 0.95rem;
        margin-top: 0.4rem;
    }
    .cloud-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 0.45rem 0.9rem;
        margin-bottom: 0.85rem;
        font-size: 0.84rem;
        color: #CBD5E1;
    }
    .login-box {
        background: linear-gradient(135deg, #111827 0%, #162238 65%, #131A2A 100%);
        border: 1px solid #24324B;
        border-radius: 18px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
    }
    @media (max-width: 768px) {
        .block-container {
            padding-top: 3.6rem;
            padding-left: 0.85rem;
            padding-right: 0.85rem;
        }
        .hero-title {
            font-size: 1.28rem;
        }
        .timer-digits {
            font-size: 3.15rem;
        }
    }
</style>
"""


def _render_html(html_str: str) -> None:
    """Renderiza HTML limpo sem indentação nem linhas vazias para evitar blocos de código Markdown."""
    limpo = "\n".join(line.strip() for line in html_str.splitlines() if line.strip())
    st.markdown(limpo, unsafe_allow_html=True)


def _obter_config_supabase() -> tuple[str, str, str] | None:
    """Lê URL e chave publicável do Supabase via st.secrets ou variáveis de ambiente."""
    if os.environ.get("DELEGACIA_FORCE_LOCAL") == "1":
        return None

    url = ""
    key = ""
    allowed_email = ""
    try:
        url = str(st.secrets.get("SUPABASE_URL", "")).strip()
        key = str(
            st.secrets.get("SUPABASE_PUBLISHABLE_KEY", "")
            or st.secrets.get("SUPABASE_KEY", "")
        ).strip()
        allowed_email = str(st.secrets.get("ALLOWED_EMAIL", "")).strip().lower()
    except Exception:
        pass

    if not url:
        url = os.environ.get("SUPABASE_URL", "").strip()
    if not key:
        key = (
            os.environ.get("SUPABASE_PUBLISHABLE_KEY", "").strip()
            or os.environ.get("SUPABASE_KEY", "").strip()
        )
    if not allowed_email:
        allowed_email = os.environ.get("ALLOWED_EMAIL", "").strip().lower()

    if url and key:
        return url, key, allowed_email
    return None


def _render_tela_login_nuvem(sb_url: str, sb_key: str, allowed_email: str) -> None:
    """Tela de autenticação segura (Supabase Auth + RLS) para sincronização entre dispositivos."""
    _, col_centro, _ = st.columns([0.15, 0.7, 0.15])
    with col_centro:
        c_masc, c_txt = st.columns([0.34, 0.66], vertical_alignment="center")
        with c_masc:
            components.html(
                render_inspetor_caramelo_html(humor="foco", tamanho=160),
                height=172,
            )
        with c_txt:
            _render_html(
                """
                <div class="login-box">
                    <div class="hero-title">🛡️ Delegacia do XP — Operação PC-SP</div>
                    <p style="color:#CBD5E1; margin:0.55rem 0 0 0; font-size:0.93rem;">
                        Entre na sua conta para sincronizar seu <strong>XP, ofensiva, revisões, caderno de erros e loja 3D</strong>
                        entre o celular, casa e trabalho com proteção por senha.
                    </p>
                </div>
                """
            )

        tab_entrar, tab_criar = st.tabs(["🔑 Entrar", "🆕 Primeiro Acesso (Criar Conta)"])

        with tab_entrar:
            with st.form("form_login_supabase"):
                email_in = st.text_input("E-mail", placeholder="seuemail@exemplo.com")
                senha_in = st.text_input("Senha", type="password", placeholder="Sua senha")
                btn_entrar = st.form_submit_button("Entrar na Delegacia", type="primary", width="stretch")
                if btn_entrar:
                    email_norm = email_in.strip().lower()
                    if not email_norm or not senha_in:
                        st.error("Preencha e-mail e senha para entrar.")
                    elif allowed_email and email_norm != allowed_email:
                        st.error("Este e-mail não está autorizado neste aplicativo privado.")
                    else:
                        try:
                            sessao = sb.sign_in(sb_url, sb_key, email_norm, senha_in)
                            st.session_state["cloud_session"] = sessao
                            st.rerun()
                        except sb.SupabaseError as exc:
                            st.error(str(exc))

            with st.expander("❓ Esqueci minha senha"):
                with st.form("form_recover_supabase"):
                    email_rec = st.text_input(
                        "Digite o e-mail cadastrado",
                        placeholder="seuemail@exemplo.com",
                        key="recover_email_in",
                    )
                    if st.form_submit_button("Enviar link de redefinição", width="stretch"):
                        email_norm = email_rec.strip().lower()
                        if allowed_email and email_norm != allowed_email:
                            st.error("Este e-mail não está autorizado neste aplicativo.")
                        else:
                            try:
                                sb.recover_password(sb_url, sb_key, email_norm)
                                st.success(
                                    "Se o e-mail estiver cadastrado, enviamos um link de redefinição. "
                                    "Confira sua caixa de entrada e o spam."
                                )
                            except sb.SupabaseError as exc:
                                st.error(str(exc))

        with tab_criar:
            st.caption("Crie sua conta gratuita uma única vez (senha com pelo menos 6 caracteres).")
            with st.form("form_signup_supabase"):
                email_up = st.text_input("E-mail para cadastro", placeholder="seuemail@exemplo.com")
                senha_up = st.text_input("Criar senha", type="password", placeholder="Mínimo 6 caracteres")
                senha_up2 = st.text_input("Confirmar senha", type="password", placeholder="Repita a senha")
                btn_criar = st.form_submit_button("Criar minha conta", type="primary", width="stretch")
                if btn_criar:
                    email_norm = email_up.strip().lower()
                    if not email_norm or not senha_up:
                        st.error("Preencha e-mail e senha.")
                    elif len(senha_up) < 6:
                        st.error("A senha precisa ter pelo menos 6 caracteres.")
                    elif senha_up != senha_up2:
                        st.error("As senhas digitadas não conferem.")
                    elif allowed_email and email_norm != allowed_email:
                        st.error("Este e-mail não está autorizado para cadastro neste aplicativo.")
                    else:
                        try:
                            res = sb.sign_up(sb_url, sb_key, email_norm, senha_up)
                            if res.get("session"):
                                st.session_state["cloud_session"] = res["session"]
                                st.rerun()
                            else:
                                st.success(
                                    "Conta criada! Confira seu e-mail (inclusive a caixa de spam), "
                                    "clique no link de confirmação do Supabase e depois faça login na aba **Entrar**."
                                )
                        except sb.SupabaseError as exc:
                            st.error(str(exc))


def _init_timer_state() -> None:
    defaults = {
        "timer_status": "idle",  # idle | running | paused | finished
        "timer_modo": "estudo",  # estudo | pausa
        "timer_total_seconds": 50 * 60,
        "timer_remaining_seconds": 50 * 60,
        "timer_end_mono": None,
        "timer_materia": db.MATERIAS_PCSP[0],
        "timer_topico": "",
        "timer_duracao_min": 50,
        "timer_tipo": "Normal",
        "timer_pausa_min": 10,
        "timer_som_ativo": True,
        "timer_agendar_revisao": True,
        "timer_saved": False,
        "mostrar_form_falha": False,
        "celebrar_xp": None,
        "tocar_som_tipo": None,
        "som_nonce": 0,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def _formatar_mm_ss(segundos: float) -> str:
    seg_int = max(0, int(round(segundos)))
    minutos, seg = divmod(seg_int, 60)
    return f"{minutos:02d}:{seg:02d}"


def _xp_sessao(duracao_min: int, tipo_sessao: str) -> int:
    mult = 2.0 if tipo_sessao == "Normal" else 1.5
    return int(round(duracao_min * mult))


def _disparar_som(tipo: str) -> None:
    if st.session_state.get("timer_som_ativo", True):
        st.session_state["som_nonce"] = int(st.session_state.get("som_nonce", 0)) + 1
        st.session_state["tocar_som_tipo"] = tipo


def _salvar_sessao_atual_uma_vez(cloud: dict[str, Any] | None = None) -> None:
    if st.session_state["timer_modo"] == "pausa":
        if not st.session_state["timer_saved"]:
            st.session_state["timer_saved"] = True
            _disparar_som("pausa")
        return

    if not st.session_state["timer_saved"]:
        dur = int(st.session_state["timer_duracao_min"])
        tipo = st.session_state["timer_tipo"]
        mat = st.session_state["timer_materia"]
        topico = str(st.session_state.get("timer_topico", "")).strip()
        db.registrar_sessao(
            materia=mat,
            duracao_minutos=dur,
            tipo_sessao=tipo,
            concluida=True,
            cloud=cloud,
        )
        rev_msg = ""
        if st.session_state.get("timer_agendar_revisao", True):
            db.agendar_revisoes_sessao(materia=mat, topico=topico, cloud=cloud)
            rev_msg = " • Revisões 24h/7d/30d agendadas!"

        st.session_state["timer_saved"] = True
        st.session_state["celebrar_xp"] = (
            f"+{_xp_sessao(dur, tipo)} XP! Sessão de {mat} ({dur} min • {tipo}) concluída!{rev_msg}"
        )
        _disparar_som("conclusao")


def _resetar_timer(duracao_min: int | None = None, modo: str = "estudo") -> None:
    minutos = duracao_min if duracao_min is not None else st.session_state["timer_duracao_min"]
    st.session_state["timer_modo"] = modo
    st.session_state["timer_status"] = "idle"
    if modo == "estudo":
        st.session_state["timer_duracao_min"] = minutos
    else:
        st.session_state["timer_pausa_min"] = minutos
    st.session_state["timer_total_seconds"] = minutos * 60
    st.session_state["timer_remaining_seconds"] = minutos * 60
    st.session_state["timer_end_mono"] = None
    st.session_state["timer_saved"] = False


def render_game_hud(g: dict, cloud: dict[str, Any] | None = None) -> None:
    """Renderiza o cabeçalho estilo jogo com o Inspetor Caramelo 3D (com acessórios) e barra de XP."""
    em_foco = st.session_state.get("timer_status") == "running" and st.session_state.get("timer_modo") == "estudo"
    em_pausa = st.session_state.get("timer_status") == "running" and st.session_state.get("timer_modo") == "pausa"
    humor = "foco" if em_foco else ("feliz" if em_pausa else g["humor_mascote"])
    if em_foco:
        fala = (
            f"Silêncio na delegacia! Bloco de {st.session_state['timer_materia']} rodando — "
            "mantém o foco que esse XP já é nosso!"
        )
    elif em_pausa:
        fala = "Pausa tática em andamento! Respira, toma uma água e já voltamos pro próximo bloco."
    else:
        fala = g["fala_mascote"]

    pct_xp = int(round(g["progresso_nivel"] * 100))

    col_mascote, col_hud = st.columns([0.23, 0.77], vertical_alignment="center")
    with col_mascote:
        components.html(
            render_inspetor_caramelo_html(
                humor=humor,
                tamanho=176,
                acessorios=g.get("itens_equipados", []),
            ),
            height=188,
        )

    with col_hud:
        prox_txt = (
            f"Faltam {g['xp_faltante']} XP para {g['proxima_patente']}"
            if g["xp_faltante"] > 0
            else "Patente Máxima Alcançada! ⭐"
        )
        dias_prova = g.get("dias_para_prova")
        prova_pill = ""
        if dias_prova is not None:
            if dias_prova > 0:
                prova_pill = f'<span class="game-pill pill-rank">⏳ Prova em {dias_prova} {"dia" if dias_prova == 1 else "dias"}</span>'
            elif dias_prova == 0:
                prova_pill = '<span class="game-pill pill-xp">🎯 Hoje é o dia da prova!</span>'
            else:
                prova_pill = f'<span class="game-pill">📅 Prova há {abs(dias_prova)}d</span>'

        _render_html(
            f"""
            <div class="hud-banner">
                <div class="hero-title">🛡️ Delegacia do XP — Operação PC-SP</div>
                <div class="pill-row">
                    <span class="game-pill pill-rank">{g['icone_patente']} Nível {g['nivel']} • {g['patente']}</span>
                    <span class="game-pill pill-xp">⚡ {g['xp_total']:,} XP</span>
                    <span class="game-pill pill-coin">🪙 {g['moedas_saldo']} moedas</span>
                    <span class="game-pill pill-streak">🔥 {g['streak']} {'dia' if g['streak'] == 1 else 'dias'}</span>
                    <span class="game-pill pill-shield">🛡️ {g['escudos_ofensiva']} {'escudo' if g['escudos_ofensiva'] == 1 else 'escudos'}</span>
                    <span class="game-pill pill-medal">🏅 {g['medalhas_desbloqueadas']}/{g['total_medalhas']}</span>
                    {prova_pill}
                </div>
                <div class="xp-track">
                    <div class="xp-fill" style="width: {max(pct_xp, 3)}%;"></div>
                </div>
                <div class="xp-caption">
                    <span>Progresso da Patente ({pct_xp}%)</span>
                    <span>{prox_txt}</span>
                </div>
                <div class="speech-bubble">
                    <div class="speech-author">🐕 Inspetor Caramelo diz:</div>
                    {fala}
                </div>
            </div>
            """
        )

    if g.get("pode_salvar_ontem"):
        c_warn, c_btn = st.columns([0.72, 0.28], vertical_alignment="center")
        with c_warn:
            st.warning(
                "🛡️ **Sua ofensiva quase quebrou ontem!** Você tem **Escudo de Ofensiva** disponível para proteger o dia de ontem e manter sua sequência viva."
            )
        with c_btn:
            if st.button("🛡️ Usar Escudo para Ontem", type="primary", width="stretch", key="btn_usar_escudo_ontem"):
                try:
                    db.usar_escudo_ofensiva(cloud=cloud)
                    st.session_state["celebrar_xp"] = "🛡️ Escudo ativado! Sua ofensiva de ontem foi salva!"
                    st.rerun()
                except ValueError as exc:
                    st.error(str(exc))


def render_dashboard(g: dict, cloud: dict[str, Any] | None = None) -> None:
    hoje = date.today()
    minutos_hoje = g["minutos_hoje"]
    streak = g["streak"]
    desempenho = db.obter_desempenho_materias(cloud=cloud)
    resumo_semanal = db.obter_resumo_semanal(hoje=hoje, cloud=cloud)
    recomendacoes = db.obter_recomendacoes_foco(hoje=hoje, cloud=cloud)
    falhas = db.listar_falhas_recentes(limite=10, cloud=cloud)
    revisoes = db.listar_revisoes(hoje=hoje, apenas_pendentes=True, cloud=cloud)
    calor = db.obter_mapa_calor(hoje=hoje, semanas=12, cloud=cloud)
    chefe = g["chefe_semanal"]

    total_questoes = sum(item["total_feitas"] for item in desempenho)
    total_acertos = sum(item["acertos"] for item in desempenho)
    taxa_geral = round((total_acertos / total_questoes) * 100.0, 1) if total_questoes else 0.0
    meta_hoje = int(g.get("meta_hoje", db.META_DIARIA_MINUTOS))
    perc_meta = round((minutos_hoje / meta_hoje) * 100.0, 1) if meta_hoje > 0 else 0.0
    termometro = db.calcular_termometro_aprovacao(cloud=cloud)
    rev_q_pend = db.listar_revisoes_questoes(apenas_pendentes=True, cloud=cloud)

    if rev_q_pend:
        cr1, cr2 = st.columns([3.0, 1.2], vertical_alignment="center")
        with cr1:
            st.warning(
                f"🧠 **Revisão Espaçada:** Você tem **{len(rev_q_pend)} questão(ões)** erradas anteriormente "
                "agendadas para revisar hoje e blindar sua memória!"
            )
        with cr2:
            if st.button("🧠 Revisar Agora", type="primary", width="stretch", key="dash_btn_rev_esp"):
                st.session_state["nav_secao"] = "🎮 Arena & Revisão"
                st.rerun()

    with st.expander(
        f"🎯 Termômetro de Prontidão PC-SP: {termometro['indice']:.1f}% — {termometro['nivel_texto']}",
        expanded=False,
    ):
        st.progress(min(1.0, termometro["indice"] / 100.0))
        ct1, ct2, ct3 = st.columns(3)
        ct1.metric("🎯 Média de Acertos", f"{termometro['taxa_acerto']:.1f}%", "Meta: 60%+")
        ct2.metric("🎓 Sala de Aula", f"{termometro['sala_perc']:.1f}%", "116 aulas")
        ct3.metric("📋 Edital Verticalizado", f"{termometro['edital_perc']:.1f}%", "Tópicos")

        st.markdown("**📅 Ciclo Semanal Personalizado (Gerado pelos seus Pontos Fracos):**")
        ciclo = db.gerar_ciclo_semanal(cloud=cloud)
        df_ciclo = pd.DataFrame(ciclo).rename(
            columns={
                "dia": "Dia",
                "meta_min": "Meta (min)",
                "foco_principal": "Foco Principal",
                "foco_secundario": "Foco Secundário",
                "min_teoria": "Teoria (min)",
                "min_questoes": "Questões (min)",
                "min_revisao": "Revisão (min)",
            }
        )
        st.dataframe(df_ciclo, width="stretch", hide_index=True)

    # Chefão da Semana (Operação Vunesp)
    boss_cls = "boss-defeated" if chefe["derrotado"] else ""
    hp_pct_restante = round((chefe["hp_restante"] / float(chefe["hp_total"])) * 100.0, 1)
    if chefe["derrotado"]:
        barra_width = 100
        barra_cls = "hp-fill hp-fill-dead"
        status_chefe = "🏆 DERROTADO! (+250 XP • +80 🪙 creditados)"
        dias_txt = f"Semana {chefe['semana_label']} conquistada!"
    else:
        barra_width = max(4, int(round(hp_pct_restante)))
        barra_cls = "hp-fill"
        status_chefe = f"❤️ {chefe['hp_restante']} / {chefe['hp_total']} HP restantes"
        dias_txt = (
            "Último dia (hoje)!"
            if chefe["dias_restantes"] == 0
            else f"Faltam {chefe['dias_restantes']} dia(s) até domingo"
        )

    st.markdown(
        f"""
        <div class="boss-card {boss_cls}">
            <div class="boss-head">
                <div class="boss-title">{chefe['icone']} Chefão da Semana: {chefe['nome']}</div>
                <span class="game-pill {'pill-medal' if chefe['derrotado'] else 'pill-streak'}">{status_chefe}</span>
            </div>
            <div class="boss-quote">"{chefe['frase']}"</div>
            <div class="hp-track">
                <div class="{barra_cls}" style="width: {barra_width}%;"></div>
            </div>
            <div class="boss-meta">
                <span>⚔️ Dano semanal: <strong>{chefe['dano_total']} HP</strong> (Estudo {chefe['dano_estudo']} • Questões {chefe['dano_questoes']} • Revisões {chefe['dano_revisoes']})</span>
                <span>📅 {chefe['semana_label']} • {dias_txt}</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    # Missões Diárias
    st.subheader("🗺️ Missões Diárias")
    q_cols = st.columns(3)
    for idx, missao in enumerate(g["missoes_diarias"]):
        done_cls = "quest-done" if missao["concluida"] else ""
        check = "✅" if missao["concluida"] else "⏳"
        with q_cols[idx]:
            st.markdown(
                f"""
                <div class="quest-card {done_cls}">
                    <div class="quest-head">
                        <span>{check} {missao['titulo']}</span>
                        <span class="quest-xp">{missao['recompensa']}</span>
                    </div>
                    <div class="quest-desc">{missao['meta_txt']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(missao["progresso"])

    # Painel de Revisões Espaçadas (24h / 7d / 30d)
    rev_devidas = [r for r in revisoes if r["status"] in ("atrasada", "hoje")]
    rev_futuras = [r for r in revisoes if r["status"] == "futura"]

    st.markdown("")
    st.subheader(f"🧠 Revisões de Hoje (Espaçadas 24h / 7d / 30d) — {len(rev_devidas)} pendente(s)")
    if rev_devidas:
        for rev in rev_devidas[:8]:
            cls_rev = "rev-late" if rev["status"] == "atrasada" else "rev-today"
            tag_status = "🔴 ATRASADA" if rev["status"] == "atrasada" else "🟡 HOJE"
            topico_txt = f" — <em>{rev['topico']}</em>" if rev["topico"] else ""
            c_info, c_ok, c_del = st.columns([0.70, 0.22, 0.08], vertical_alignment="center")
            with c_info:
                st.markdown(
                    f"""
                    <div class="rev-card {cls_rev}">
                        <strong>{tag_status} • [{rev['etapa']}] {rev['materia']}</strong>{topico_txt}
                        <div style="font-size:0.78rem; color:#94A3B8; margin-top:2px;">
                            Estudado em {rev['data_origem']} • Revisão prevista: {rev['data_revisao']}
                        </div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            with c_ok:
                if st.button("✅ Concluir (+25 XP)", key=f"rev_ok_{rev['id']}", width="stretch"):
                    db.concluir_revisao(rev["id"], True, cloud=cloud)
                    st.session_state["celebrar_xp"] = f"🧠 Revisão [{rev['etapa']}] de {rev['materia']} concluída! +25 XP e +15 🪙!"
                    st.rerun()
            with c_del:
                if st.button("🗑️", key=f"rev_del_{rev['id']}", width="stretch"):
                    db.excluir_revisao(rev["id"], cloud=cloud)
                    st.rerun()
    else:
        st.caption("Nenhuma revisão vencendo hoje! Ao concluir sessões no Timer, as revisões de 24h, 7d e 30d aparecem aqui automaticamente.")

    if rev_futuras:
        with st.expander(f"📅 Ver próximas revisões agendadas ({len(rev_futuras)})"):
            df_fut = pd.DataFrame(rev_futuras)[["data_revisao", "etapa", "materia", "topico"]]
            df_fut.columns = ["Data Revisão", "Etapa", "Matéria", "Tópico"]
            st.dataframe(df_fut, width="stretch", hide_index=True)

    st.markdown("")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "Progresso Hoje",
        f"{minutos_hoje} / {meta_hoje} min",
        f"{perc_meta:.0f}% da meta",
    )
    c2.metric(
        "Streak (Ofensiva)",
        f"🔥 {streak} {'dia' if streak == 1 else 'dias'}",
        f"🛡️ {g['escudos_ofensiva']} escudo(s)",
    )
    c3.metric(
        "Taxa de Acerto Geral",
        f"{taxa_geral:.1f}%" if total_questoes else "—",
        f"{total_acertos}/{total_questoes} acertos" if total_questoes else "Sem questões",
    )
    c4.metric(
        "Revisões Concluídas",
        f"{g['revisoes_concluidas']}",
        f"{len(falhas)} falha(s) no radar",
    )

    st.progress(
        min(minutos_hoje / float(meta_hoje), 1.0),
        text=f"Meta de hoje ({meta_hoje} min): {minutos_hoje} min concluídos ({perc_meta:.1f}%)",
    )

    with st.expander("⚙️ Configurar Meta Flexível (Dia Útil / Fim de Semana) & Data da Prova"):
        with st.form("form_config_metas"):
            cm1, cm2, cm3, cm4 = st.columns([1, 1, 1.1, 0.9], vertical_alignment="bottom")
            with cm1:
                m_sem = st.number_input(
                    "Meta Seg–Sex (min)",
                    min_value=20,
                    max_value=720,
                    value=int(g.get("meta_semana_min", 240)),
                    step=10,
                )
            with cm2:
                m_fds = st.number_input(
                    "Meta Sáb–Dom (min)",
                    min_value=20,
                    max_value=720,
                    value=int(g.get("meta_fim_semana_min", 240)),
                    step=10,
                )
            with cm3:
                dt_atual = date.fromisoformat(g["data_prova"]) if g.get("data_prova") else date.today()
                dt_prova_in = st.date_input("Data prevista da prova", value=dt_atual)
            with cm4:
                usar_dt = st.checkbox("Ativar contagem", value=bool(g.get("data_prova")))

            if st.form_submit_button("💾 Salvar Metas e Prova", type="primary"):
                db.salvar_config_metas(
                    meta_semana_min=int(m_sem),
                    meta_fim_semana_min=int(m_fds),
                    data_prova=dt_prova_in.isoformat() if usar_dt else None,
                    cloud=cloud,
                )
                st.toast("Metas e contagem regressiva atualizadas!", icon="⚙️")
                st.rerun()

    st.divider()
    col_esq, col_dir = st.columns([1.25, 1])

    with col_esq:
        st.subheader("Consistência nos Últimos 7 Dias")
        df_sem = pd.DataFrame(resumo_semanal)
        cores = [
            "#22C55E" if m >= meta_hoje else ("#38BDF8" if m > 0 else "#334155")
            for m in df_sem["minutos"]
        ]
        fig_sem = go.Figure()
        fig_sem.add_trace(
            go.Bar(
                x=df_sem["label"],
                y=df_sem["minutos"],
                marker_color=cores,
                text=[f"{m} min" if m > 0 else "0" for m in df_sem["minutos"]],
                textposition="outside",
                hovertemplate="<b>%{x}</b><br>Estudado: %{y} min<extra></extra>",
            )
        )
        fig_sem.add_hline(
            y=meta_hoje,
            line_dash="dash",
            line_color="#F59E0B",
            annotation_text=f"Meta hoje ({meta_hoje} min)",
            annotation_position="top left",
        )
        max_y = max(meta_hoje + 40, int(df_sem["minutos"].max()) + 40)
        fig_sem.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=340,
            margin=dict(l=10, r=10, t=25, b=10),
            yaxis=dict(title="Minutos", range=[0, max_y], gridcolor="#1E293B"),
            xaxis=dict(title=""),
            showlegend=False,
        )
        st.plotly_chart(fig_sem, width="stretch")

    with col_dir:
        st.subheader("Taxa de Acerto por Matéria")
        if desempenho:
            df_mat = pd.DataFrame(desempenho)
            cores_mat = [
                "#22C55E" if t >= 80 else ("#F59E0B" if t >= 65 else "#EF4444")
                for t in df_mat["taxa_acerto"]
            ]
            fig_mat = go.Figure()
            fig_mat.add_trace(
                go.Bar(
                    x=df_mat["taxa_acerto"],
                    y=df_mat["materia"],
                    orientation="h",
                    marker_color=cores_mat,
                    text=[
                        f"{row['taxa_acerto']:.1f}% ({row['acertos']}/{row['total_feitas']})"
                        for _, row in df_mat.iterrows()
                    ],
                    textposition="auto",
                )
            )
            fig_mat.add_vline(
                x=80,
                line_dash="dot",
                line_color="#94A3B8",
                annotation_text="Alvo 80%",
                annotation_position="top right",
            )
            fig_mat.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                height=340,
                margin=dict(l=10, r=15, t=25, b=10),
                xaxis=dict(title="Acerto (%)", range=[0, 108], gridcolor="#1E293B"),
                yaxis=dict(title=""),
                showlegend=False,
            )
            st.plotly_chart(fig_mat, width="stretch")
        else:
            st.info("Nenhuma questão lançada ainda. Use a aba **Questões & Erros** para medir seu percentual por disciplina.")

    st.divider()
    st.subheader("🟩 Mapa de Calor de Constância (Últimas 12 Semanas)")
    st.caption(
        f"Últimos 84 dias: **{calor['dias_estudados']} dia(s) estudados** • "
        f"**{calor['dias_meta_batida']} dia(s) com meta 4h batida** • "
        f"**{calor['dias_escudo']} dia(s) salvos por Escudo (azul)**."
    )
    escala_calor = [
        [0.0, "#161B22"],
        [0.2, "#0EA5E9"],  # Escudo de Ofensiva
        [0.4, "#0E4429"],  # 1-59 min
        [0.6, "#006D32"],  # 60-149 min
        [0.8, "#26A641"],  # 150-239 min
        [1.0, "#39D353"],  # 240+ min (Meta!)
    ]
    fig_calor = go.Figure(
        data=go.Heatmap(
            z=calor["z"],
            x=calor["x_labels"],
            y=calor["y_labels"],
            text=calor["hover"],
            hoverinfo="text",
            colorscale=escala_calor,
            zmin=0,
            zmax=5,
            showscale=False,
            xgap=4,
            ygap=4,
        )
    )
    fig_calor.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=230,
        margin=dict(l=10, r=10, t=10, b=20),
        yaxis=dict(autorange="reversed", showgrid=False, zeroline=False),
        xaxis=dict(title="Semana (segunda-feira)", showgrid=False, zeroline=False),
    )
    st.plotly_chart(fig_calor, width="stretch")

    st.divider()
    st.subheader("🎯 Onde Focar Mais Hoje — Recomendações do Inspetor")
    st.caption(
        "Prioridade calculada automaticamente combinando seu percentual de acertos, minutos estudados nos últimos 7 dias e peso no edital da PC-SP."
    )

    top3 = recomendacoes[:3]
    rec_cols = st.columns(3)
    for idx, rec in enumerate(top3, start=1):
        border_cls = (
            "rec-high"
            if rec["score_prioridade"] >= 65
            else ("rec-med" if rec["score_prioridade"] >= 30 else "rec-low")
        )
        acerto_txt = f"{rec['taxa_acerto']:.1f}%" if rec["taxa_acerto"] is not None else "Sem questões"
        with rec_cols[idx - 1]:
            st.markdown(
                f"""
                <div class="rec-card {border_cls}">
                    <div class="rec-rank">#{idx} Prioridade • {rec['nivel']} ({rec['score_prioridade']:.0f}/100)</div>
                    <div class="rec-title">{rec['materia']}</div>
                    <div class="rec-stats">
                        Acerto: <strong>{acerto_txt}</strong> &nbsp;|&nbsp;
                        7 dias: <strong>{rec['minutos_7d']} min</strong> &nbsp;|&nbsp;
                        Peso: <strong>{rec['peso_label']}</strong>
                    </div>
                    <div class="rec-action">{rec['motivo_recomendacao']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("")
    df_rec_plot = pd.DataFrame(recomendacoes).iloc[::-1]
    cores_rec = [
        "#EF4444" if s >= 65 else ("#F59E0B" if s >= 30 else "#22C55E")
        for s in df_rec_plot["score_prioridade"]
    ]
    custom_hover = []
    for _, row in df_rec_plot.iterrows():
        acerto_hover = (
            f"{row['taxa_acerto']:.1f}%" if pd.notna(row["taxa_acerto"]) else "Sem questões"
        )
        custom_hover.append(
            f"<b>{row['materia']}</b><br>"
            f"Urgência: {row['score_prioridade']:.0f}/100 ({row['nivel']})<br>"
            f"Acerto: {acerto_hover}<br>"
            f"Estudado (7d): {row['minutos_7d']} min | Peso edital: {row['peso_label']}<br>"
            f"Ação: {row['motivo_recomendacao']}"
        )
    fig_prio = go.Figure()
    fig_prio.add_trace(
        go.Bar(
            x=df_rec_plot["score_prioridade"],
            y=df_rec_plot["materia"],
            orientation="h",
            marker_color=cores_rec,
            text=[f"{s:.0f} pts" for s in df_rec_plot["score_prioridade"]],
            textposition="outside",
            hovertext=custom_hover,
            hoverinfo="text",
        )
    )
    fig_prio.add_vline(
        x=65,
        line_dash="dash",
        line_color="#EF4444",
        annotation_text="Zona Crítica (65+)",
        annotation_position="top right",
    )
    fig_prio.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=400,
        margin=dict(l=10, r=40, t=30, b=10),
        xaxis=dict(title="Índice de Urgência / Prioridade de Foco (0–100)", range=[0, 112], gridcolor="#1E293B"),
        yaxis=dict(title=""),
        showlegend=False,
    )
    st.plotly_chart(fig_prio, width="stretch")

    if falhas:
        st.subheader("Radar de Sabotagem (Últimas Falhas / Pulos)")
        df_falhas = pd.DataFrame(falhas)[["data", "motivo", "observacao"]]
        df_falhas.columns = ["Data", "Motivo", "Observação"]
        st.dataframe(df_falhas, width="stretch", hide_index=True)

        with st.expander("🗑️ Excluir uma falha registrada"):
            op_falhas = {
                f"#{f['id']} • {f['data']} — {f['motivo']} ({f['observacao'] or 'sem obs.'})": f["id"]
                for f in falhas
            }
            sel_f = st.selectbox("Selecione a falha", options=list(op_falhas.keys()), key="sel_del_falha")
            if st.button("Excluir falha selecionada", key="btn_del_falha"):
                db.excluir_falha(op_falhas[sel_f], cloud=cloud)
                st.toast("Registro de falha removido!", icon="🗑️")
                st.rerun()


def render_foco(cloud: dict[str, Any] | None = None) -> None:
    _init_timer_state()
    ativo = st.session_state["timer_status"] in ("running", "paused")

    st.subheader("⏱️ Missão de Foco — Timer, Som & Pausa Guiada")
    col_m, col_t = st.columns([1.4, 1])

    with col_m:
        materia_sel = st.selectbox(
            "Matéria do Edital PC-SP",
            options=list(db.MATERIAS_PCSP),
            index=list(db.MATERIAS_PCSP).index(st.session_state["timer_materia"]),
            disabled=ativo,
        )
        topico_sel = st.text_input(
            "Assunto / Tópico estudado (opcional — vai para a Revisão Espaçada)",
            value=st.session_state.get("timer_topico", ""),
            placeholder="Ex.: Inquérito Policial, Crimes contra o Patrimônio, Crase...",
            disabled=ativo,
        )

    opcoes_bloco = {
        "50 min — Foco Profundo (Normal • +100 XP)": (50, "Normal"),
        "20 min — Bloco Curto / Modo Resgate (+30 XP)": (20, "Modo Resgate"),
    }
    chave_atual = (
        "50 min — Foco Profundo (Normal • +100 XP)"
        if st.session_state["timer_duracao_min"] == 50
        else "20 min — Bloco Curto / Modo Resgate (+30 XP)"
    )

    with col_t:
        bloco_sel = st.radio(
            "Tempo & Recompensa",
            options=list(opcoes_bloco.keys()),
            index=list(opcoes_bloco.keys()).index(chave_atual),
            horizontal=False,
            disabled=ativo,
        )
        c_cfg1, c_cfg2 = st.columns(2)
        with c_cfg1:
            st.session_state["timer_som_ativo"] = st.checkbox(
                "🔔 Som ao terminar",
                value=bool(st.session_state.get("timer_som_ativo", True)),
            )
        with c_cfg2:
            st.session_state["timer_agendar_revisao"] = st.checkbox(
                "🧠 Revisão 24h/7d/30d",
                value=bool(st.session_state.get("timer_agendar_revisao", True)),
            )

    duracao_sel, tipo_sel = opcoes_bloco[bloco_sel]
    if not ativo:
        st.session_state["timer_materia"] = materia_sel
        st.session_state["timer_topico"] = topico_sel
        if (
            st.session_state["timer_modo"] == "estudo"
            and (
                duracao_sel != st.session_state["timer_duracao_min"]
                or tipo_sel != st.session_state["timer_tipo"]
            )
        ):
            st.session_state["timer_tipo"] = tipo_sel
            _resetar_timer(duracao_sel, modo="estudo")

    @st.fragment(run_every=1)
    def _timer_display() -> None:
        status = st.session_state["timer_status"]
        modo = st.session_state["timer_modo"]
        total_sec = st.session_state["timer_total_seconds"]

        if status == "running" and st.session_state["timer_end_mono"] is not None:
            restante = st.session_state["timer_end_mono"] - time.monotonic()
            if restante <= 0:
                st.session_state["timer_remaining_seconds"] = 0
                st.session_state["timer_status"] = "finished"
                st.session_state["timer_end_mono"] = None
                _salvar_sessao_atual_uma_vez(cloud=cloud)
                status = "finished"
                restante = 0
            else:
                st.session_state["timer_remaining_seconds"] = restante
        else:
            restante = st.session_state["timer_remaining_seconds"]

        progresso = 1.0 - (restante / total_sec) if total_sec > 0 else 1.0
        progresso = min(max(progresso, 0.0), 1.0)

        if modo == "pausa":
            badge_cls = "badge-pausa"
            running_cls = "timer-break-running" if status == "running" else ""
            badge_txt = f"☕ PAUSA GUIADA • {st.session_state['timer_pausa_min']} min"
            titulo_meta = "Descanso Estratégico (longe das redes sociais!)"
            status_label = {
                "idle": "Pronto para descansar",
                "running": "Descanse os olhos, beba água e alongue-se",
                "paused": "Pausa interrompida",
                "finished": "Pausa encerrada! Hora de voltar para a missão!",
            }[status]
        else:
            badge_cls = "badge-normal" if st.session_state["timer_tipo"] == "Normal" else "badge-resgate"
            running_cls = "timer-running" if status == "running" else ""
            xp_recompensa = _xp_sessao(st.session_state["timer_duracao_min"], st.session_state["timer_tipo"])
            badge_txt = f"{st.session_state['timer_tipo']} • {st.session_state['timer_duracao_min']} min • +{xp_recompensa} XP"
            titulo_meta = st.session_state["timer_materia"]
            status_label = {
                "idle": "Pronto para iniciar a missão",
                "running": "Em andamento — Inspetor Caramelo está de olho!",
                "paused": "Pausado — retome assim que puder",
                "finished": f"Missão cumprida! +{xp_recompensa} XP creditados!",
            }[status]

        st.markdown(
            f"""
            <div class="timer-card {running_cls}">
                <div class="timer-badge {badge_cls}">{badge_txt}</div>
                <div class="timer-digits">{_formatar_mm_ss(restante)}</div>
                <div class="timer-meta">
                    <strong>{titulo_meta}</strong> — {status_label}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(progresso)

        if st.session_state.get("tocar_som_tipo"):
            tipo_som = st.session_state["tocar_som_tipo"]
            nonce = st.session_state.get("som_nonce", 1)
            components.html(render_som_alerta_html(tipo=tipo_som, nonce=nonce), height=0)
            st.session_state["tocar_som_tipo"] = None

        if status == "finished" and modo == "estudo":
            xp_recompensa = _xp_sessao(st.session_state["timer_duracao_min"], st.session_state["timer_tipo"])
            st.success(
                f"🎉 Missão concluída e salva: **{st.session_state['timer_materia']}** "
                f"({st.session_state['timer_duracao_min']} min • {st.session_state['timer_tipo']} • **+{xp_recompensa} XP**)."
            )
        elif status == "finished" and modo == "pausa":
            st.info("☕ Pausa guiada concluída! Clique em **Iniciar Missão** para o próximo bloco.")

    _timer_display()

    b1, b2, b3, b4 = st.columns(4)
    status_atual = st.session_state["timer_status"]
    modo_atual = st.session_state["timer_modo"]

    with b1:
        if status_atual in ("idle", "finished"):
            if st.button("▶ Iniciar Missão", type="primary", width="stretch"):
                _resetar_timer(duracao_sel, modo="estudo")
                st.session_state["timer_tipo"] = tipo_sel
                st.session_state["timer_status"] = "running"
                st.session_state["timer_end_mono"] = (
                    time.monotonic() + st.session_state["timer_remaining_seconds"]
                )
                st.session_state["mostrar_form_falha"] = False
                st.rerun()
        elif status_atual == "running":
            if st.button("⏸ Pausar", width="stretch"):
                restante = max(0.0, st.session_state["timer_end_mono"] - time.monotonic())
                st.session_state["timer_remaining_seconds"] = restante
                st.session_state["timer_end_mono"] = None
                st.session_state["timer_status"] = "paused"
                st.rerun()
        elif status_atual == "paused":
            if st.button("▶ Retomar", type="primary", width="stretch"):
                st.session_state["timer_status"] = "running"
                st.session_state["timer_end_mono"] = (
                    time.monotonic() + st.session_state["timer_remaining_seconds"]
                )
                st.rerun()

    with b2:
        lbl_concluir = "✅ Encerrar Pausa" if modo_atual == "pausa" else "✅ Concluir e Resgatar XP"
        if st.button(lbl_concluir, width="stretch", disabled=(status_atual == "finished")):
            st.session_state["timer_remaining_seconds"] = 0
            st.session_state["timer_end_mono"] = None
            st.session_state["timer_status"] = "finished"
            _salvar_sessao_atual_uma_vez(cloud=cloud)
            st.rerun()

    with b3:
        pausa_sugerida = 10 if st.session_state["timer_duracao_min"] >= 50 else 5
        if st.button(f"☕ Pausa Guiada ({pausa_sugerida} min)", width="stretch"):
            _resetar_timer(pausa_sugerida, modo="pausa")
            st.session_state["timer_status"] = "running"
            st.session_state["timer_end_mono"] = (
                time.monotonic() + st.session_state["timer_remaining_seconds"]
            )
            st.rerun()

    with b4:
        if st.button("⚠️ Registrar Falha / Pular", width="stretch"):
            st.session_state["mostrar_form_falha"] = not st.session_state["mostrar_form_falha"]

    c_aux1, c_aux2, _ = st.columns([0.22, 0.22, 0.56])
    with c_aux1:
        if st.button("↺ Resetar Timer", width="stretch"):
            _resetar_timer(duracao_sel, modo="estudo")
            st.rerun()
    with c_aux2:
        if st.button("🔊 Testar Som", width="stretch"):
            _disparar_som("conclusao")
            st.rerun()

    if st.session_state["mostrar_form_falha"]:
        st.markdown("---")
        with st.form("form_falha", clear_on_submit=True):
            st.markdown("#### ⚠️ Registrar Falha / Pular Sessão")
            st.caption(
                "O Inspetor Caramelo não julga — mas exige honestidade! Registrar o gatilho real desbloqueia a medalha Mente Blindada."
            )
            motivo = st.selectbox(
                "Motivo obrigatório *",
                options=["Selecione um motivo...", *db.MOTIVOS_FALHA],
            )
            observacao = st.text_input(
                "Observação (opcional)",
                placeholder="Ex.: Abri o celular na metade do bloco / cheguei exausto do trabalho",
            )
            enviou_falha = st.form_submit_button("Confirmar Registro de Falha", type="primary")
            if enviou_falha:
                if motivo == "Selecione um motivo...":
                    st.error("Selecione um motivo válido antes de registrar a falha.")
                else:
                    db.registrar_falha(motivo=motivo, observacao=observacao, cloud=cloud)
                    _resetar_timer(duracao_sel, modo="estudo")
                    st.session_state["mostrar_form_falha"] = False
                    st.toast(f"Falha registrada ({motivo}). Tente um Modo Resgate de 20 min!", icon="🐕")
                    st.rerun()

    st.divider()
    st.subheader("Últimas Sessões Concluídas")
    sessoes = db.listar_sessoes_recentes(limite=12, cloud=cloud)
    if sessoes:
        df_s = pd.DataFrame(sessoes)[["data", "materia", "duracao_minutos", "tipo_sessao"]]
        df_s.columns = ["Data", "Matéria", "Duração (min)", "Tipo"]
        st.dataframe(df_s, width="stretch", hide_index=True)

        with st.expander("🗑️ Excluir uma sessão lançada por engano"):
            op_sessoes = {
                f"#{s['id']} • {s['data']} — {s['materia']} ({s['duracao_minutos']} min • {s['tipo_sessao']})": s["id"]
                for s in sessoes
            }
            sel_s = st.selectbox("Selecione a sessão", options=list(op_sessoes.keys()), key="sel_del_sessao")
            if st.button("Excluir sessão selecionada", key="btn_del_sessao"):
                db.excluir_sessao(op_sessoes[sel_s], cloud=cloud)
                st.toast("Sessão excluída com sucesso!", icon="🗑️")
                st.rerun()
    else:
        st.caption("Nenhuma sessão registrada ainda. Inicie sua primeira missão acima!")


def render_questoes(cloud: dict[str, Any] | None = None) -> None:
    st.subheader("📝 Lançamento Rápido de Questões (+2 XP/questão +3 XP/acerto)")

    with st.form("form_questoes", clear_on_submit=True):
        c1, c2, c3, c4 = st.columns([1.6, 1, 1, 1])
        with c1:
            materia = st.selectbox("Matéria", options=list(db.MATERIAS_PCSP))
        with c2:
            total_feitas = st.number_input("Total feitas", min_value=1, max_value=500, value=20, step=1)
        with c3:
            acertos = st.number_input("Acertos", min_value=0, max_value=500, value=16, step=1)
        with c4:
            data_bloco = st.date_input("Data", value=date.today())

        salvar = st.form_submit_button("Salvar Bloco e Somar XP", type="primary")
        if salvar:
            if acertos > total_feitas:
                st.error("O número de acertos não pode ser maior que o total de questões feitas.")
            else:
                db.registrar_questoes(
                    materia=materia,
                    total_feitas=int(total_feitas),
                    acertos=int(acertos),
                    data=data_bloco.isoformat(),
                    cloud=cloud,
                )
                perc = round((acertos / total_feitas) * 100.0, 1)
                xp_ganho = int(total_feitas) * 2 + int(acertos) * 3
                st.toast(f"⚡ +{xp_ganho} XP! {materia}: {perc:.1f}% de acerto!", icon="🎯")
                if perc >= 80.0:
                    st.balloons()
                st.success(
                    f"Bloco salvo: **{materia}** — {acertos}/{total_feitas} (**{perc:.1f}%**) • **+{xp_ganho} XP**."
                )

    st.divider()
    desempenho = db.obter_desempenho_materias(cloud=cloud)
    col_resumo, col_hist = st.columns([1, 1.2])

    with col_resumo:
        st.subheader("Desempenho Acumulado por Matéria")
        if desempenho:
            df_des = pd.DataFrame(desempenho)[
                ["materia", "total_feitas", "acertos", "erros", "taxa_acerto"]
            ]
            df_des.columns = ["Matéria", "Feitas", "Acertos", "Erros", "Acerto (%)"]
            st.dataframe(
                df_des,
                width="stretch",
                hide_index=True,
                column_config={
                    "Acerto (%)": st.column_config.ProgressColumn(
                        "Acerto (%)",
                        format="%.1f%%",
                        min_value=0,
                        max_value=100,
                    )
                },
            )
        else:
            st.info("Lance seu primeiro bloco de questões para ver o ranking de desempenho.")

    with col_hist:
        st.subheader("Histórico Recente de Blocos")
        recentes = db.listar_questoes_recentes(limite=15, cloud=cloud)
        if recentes:
            df_rec = pd.DataFrame(recentes)[
                ["data", "materia", "total_feitas", "acertos", "taxa_acerto"]
            ]
            df_rec.columns = ["Data", "Matéria", "Feitas", "Acertos", "Acerto (%)"]
            st.dataframe(df_rec, width="stretch", hide_index=True)

            with st.expander("✏️ Editar ou Excluir um bloco de questões"):
                mapa_q = {
                    f"#{q['id']} • {q['data']} — {q['materia']} ({q['acertos']}/{q['total_feitas']})": q
                    for q in recentes
                }
                sel_q_lbl = st.selectbox("Escolha o bloco", options=list(mapa_q.keys()), key="sel_edit_q")
                alvo_q = mapa_q[sel_q_lbl]
                ec1, ec2, ec3, ec4 = st.columns([1.4, 0.8, 0.8, 1])
                with ec1:
                    nova_mat = st.selectbox(
                        "Matéria",
                        options=list(db.MATERIAS_PCSP),
                        index=list(db.MATERIAS_PCSP).index(alvo_q["materia"])
                        if alvo_q["materia"] in db.MATERIAS_PCSP
                        else 0,
                        key="edit_q_mat",
                    )
                with ec2:
                    novo_tot = st.number_input("Feitas", min_value=1, max_value=500, value=int(alvo_q["total_feitas"]), key="edit_q_tot")
                with ec3:
                    novo_ac = st.number_input("Acertos", min_value=0, max_value=500, value=int(alvo_q["acertos"]), key="edit_q_ac")
                with ec4:
                    nova_data = st.date_input("Data", value=date.fromisoformat(alvo_q["data"]), key="edit_q_dt")

                bc1, bc2 = st.columns(2)
                with bc1:
                    if st.button("💾 Salvar alteração", type="primary", width="stretch", key="btn_save_edit_q"):
                        if novo_ac > novo_tot:
                            st.error("Acertos não podem ser maiores que feitas.")
                        else:
                            db.atualizar_questoes(
                                alvo_q["id"],
                                nova_mat,
                                int(novo_tot),
                                int(novo_ac),
                                nova_data.isoformat(),
                                cloud=cloud,
                            )
                            st.toast("Bloco atualizado!", icon="✅")
                            st.rerun()
                with bc2:
                    if st.button("🗑️ Excluir este bloco", width="stretch", key="btn_del_edit_q"):
                        db.excluir_questoes(alvo_q["id"], cloud=cloud)
                        st.toast("Bloco excluído!", icon="🗑️")
                        st.rerun()
        else:
            st.caption("Nenhum bloco registrado ainda.")

    # Caderno de Erros de Bolso (Pegadinhas Vunesp)
    st.divider()
    st.subheader("📓 Caderno de Erros de Bolso (Pegadinhas Vunesp)")
    st.caption("Anote em 1 frase o que te derrubou na questão para revisar rapidinho pelo celular antes da prova.")

    with st.form("form_caderno_erros", clear_on_submit=True):
        fe1, fe2 = st.columns([1.2, 1.8])
        with fe1:
            mat_erro = st.selectbox("Matéria do erro", options=list(db.MATERIAS_PCSP), key="erro_mat_in")
        with fe2:
            top_erro = st.text_input("Tópico / Artigo (opcional)", placeholder="Ex.: Art. 10 CPP • Prazos do Inquérito")
        pegadinha = st.text_input(
            "Qual foi o erro ou pegadinha? *",
            placeholder="Ex.: Confundi prazo de 10 dias (réu preso) com 30 dias (réu solto) no IP",
        )
        correcao = st.text_input(
            "Regra certa / Bizu para não errar mais",
            placeholder="Ex.: CPP comum: 10d preso / 30d solto. Lei de Drogas: 30d preso / 90d solto (duplicável).",
        )
        if st.form_submit_button("Salvar no Caderno de Erros", type="primary"):
            if not pegadinha.strip():
                st.error("Descreva o erro ou pegadinha antes de salvar.")
            else:
                db.registrar_erro_estudo(
                    materia=mat_erro,
                    erro_pegadinha=pegadinha,
                    correcao=correcao,
                    topico=top_erro,
                    cloud=cloud,
                )
                st.toast("Anotado no Caderno de Erros!", icon="📓")
                st.rerun()

    cf1, cf2 = st.columns([1.2, 1])
    with cf1:
        filtro_mat = st.selectbox("Filtrar por matéria", options=["Todas", *db.MATERIAS_PCSP], key="filtro_erro_mat")
    with cf2:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        so_abertos = st.checkbox("Mostrar apenas ainda não dominados", value=False, key="filtro_erro_aberto")

    erros = db.listar_erros_estudo(materia=filtro_mat, apenas_nao_revisados=so_abertos, cloud=cloud)
    if erros:
        cd1, cd2, _ = st.columns([0.28, 0.28, 0.44])
        with cd1:
            st.download_button(
                "📥 Baixar CSV (Excel)",
                data=db.exportar_caderno_erros_csv(erros),
                file_name="caderno_erros_pcsp.csv",
                mime="text/csv",
                width="stretch",
            )
        with cd2:
            st.download_button(
                "🖨️ Baixar Resumo (.md)",
                data=db.exportar_caderno_erros_markdown(erros),
                file_name="caderno_erros_pcsp.md",
                mime="text/markdown",
                width="stretch",
            )
        st.markdown("")
        for err in erros[:25]:
            cls_e = "err-done" if err["revisado"] else "err-open"
            badge_e = "✅ DOMINADO" if err["revisado"] else "📌 REVISAR"
            top_e = f" • {err['topico']}" if err["topico"] else ""
            corr_html = (
                f"<div style='color:#86EFAC; font-size:0.86rem; margin-top:4px;'>💡 <strong>Bizu:</strong> {err['correcao']}</div>"
                if err["correcao"]
                else ""
            )
            ce1, ce2, ce3 = st.columns([0.74, 0.18, 0.08], vertical_alignment="center")
            with ce1:
                _render_html(
                    f"""
                    <div class="err-card {cls_e}">
                        <div style="font-size:0.76rem; color:#94A3B8; font-weight:700;">
                            {badge_e} • {err['materia']}{top_e} ({err['data']})
                        </div>
                        <div style="color:#F8FAFC; font-size:0.92rem; margin-top:3px;">
                            {err['erro_pegadinha']}
                        </div>
                        {corr_html}
                    </div>
                    """
                )
            with ce2:
                lbl_btn = "↩️ Reabrir" if err["revisado"] else "✅ Dominado"
                if st.button(lbl_btn, key=f"err_tog_{err['id']}", width="stretch"):
                    db.marcar_erro_revisado(err["id"], not err["revisado"], cloud=cloud)
                    st.rerun()
            with ce3:
                if st.button("🗑️", key=f"err_del_{err['id']}", width="stretch"):
                    db.excluir_erro_estudo(err["id"], cloud=cloud)
                    st.rerun()
    else:
        st.caption("Nenhum erro anotado com este filtro. Anote suas pegadinhas da Vunesp acima!")


def render_arena_gamificada(cloud: dict[str, Any] | None = None) -> None:
    """Arena Gamificada com combo, multiplicador de XP, som e animações usando questões dos PDFs."""
    total_banco = len(arena.carregar_questoes_conteudo())
    st.subheader(f"🎮 Arena Vunesp — Desafio dos PDFs ({total_banco} questões reais)")
    st.caption(
        "Questões no padrão da banca Vunesp para PC-SP com **Combo multiplicador (até 3x)**, "
        "animações de acerto/erro, som de vitória e comentários objetivos do Inspetor Caramelo."
    )

    if total_banco == 0:
        st.info("Nenhuma questão extraída encontrada em `questoes_conteudo.json`.")
        return

    materias_arena = ["Todas (Desafio Misto Vunesp)", *arena.listar_materias_arena()]
    ca1, ca2, ca3, ca4 = st.columns([1.4, 0.7, 0.9, 1.0], vertical_alignment="bottom")
    with ca1:
        mat_ar = st.selectbox("Matéria da Arena", options=materias_arena, key="arena_mat_sel")
    with ca2:
        qtd_ar = st.selectbox("Questões", options=[5, 10, 15, 20, 30, 50], index=1, key="arena_qtd_sel")
    with ca3:
        so_vunesp = st.checkbox("🏛️ Priorizar VUNESP", value=True, key="arena_only_vunesp")
    with ca4:
        if st.button("🚀 Novo Desafio", type="primary", width="stretch", key="btn_arena_start"):
            st.session_state["arena_questoes"] = arena.sortear_desafio_arena(
                materia=mat_ar, quantidade=int(qtd_ar), apenas_vunesp=so_vunesp
            )
            st.session_state["arena_idx"] = 0
            st.session_state["arena_combo"] = 0
            st.session_state["arena_max_combo"] = 0
            st.session_state["arena_xp"] = 0
            st.session_state["arena_acertos"] = 0
            st.session_state["arena_respondida"] = False
            st.session_state["arena_ultima_ok"] = None
            st.session_state["arena_ultima_letra"] = None
            st.session_state["arena_salvo"] = False
            st.session_state["arena_por_materia"] = {}
            st.session_state["arena_err_salvo"] = False
            st.rerun()

    if "arena_questoes" not in st.session_state:
        st.session_state["arena_questoes"] = arena.sortear_desafio_arena(
            materia=mat_ar, quantidade=int(qtd_ar), apenas_vunesp=so_vunesp
        )
        st.session_state["arena_idx"] = 0
        st.session_state["arena_combo"] = 0
        st.session_state["arena_max_combo"] = 0
        st.session_state["arena_xp"] = 0
        st.session_state["arena_acertos"] = 0
        st.session_state["arena_respondida"] = False
        st.session_state["arena_ultima_ok"] = None
        st.session_state["arena_ultima_letra"] = None
        st.session_state["arena_salvo"] = False
        st.session_state["arena_por_materia"] = {}
        st.session_state["arena_err_salvo"] = False

    lista_q = st.session_state["arena_questoes"]
    if not lista_q:
        st.warning("Nenhuma questão encontrada com esse filtro.")
        return

    idx = int(st.session_state.get("arena_idx", 0))
    total_rodada = len(lista_q)
    combo = int(st.session_state.get("arena_combo", 0))
    mult = arena.calcular_multiplicador_combo(combo)
    xp_arena = int(st.session_state.get("arena_xp", 0))
    acertos = int(st.session_state.get("arena_acertos", 0))

    # HUD animado da Arena
    combo_cls = "arena-combo-hot" if combo >= 2 else ""
    _render_html(
        f"""
        <div class="arena-hud">
            <span class="game-pill pill-rank">🎯 Questão {min(idx + 1, total_rodada)}/{total_rodada}</span>
            <span class="game-pill {combo_cls}">🔥 Combo: {combo}x (Mult. {mult:.1f}x)</span>
            <span class="game-pill pill-xp">⚡ +{xp_arena} XP na Arena</span>
            <span class="game-pill pill-medal">✅ {acertos} acerto(s)</span>
        </div>
        """
    )
    st.progress(min(1.0, idx / float(total_rodada)))

    # Tela final de vitória da Arena
    if idx >= total_rodada:
        perc_ar = round((acertos / float(total_rodada)) * 100.0, 1)
        _render_html(
            f"""
            <div class="arena-card arena-win" style="text-align:center;">
                <div style="font-size:2.4rem;">🏆</div>
                <div class="hero-title">Desafio da Arena Concluído!</div>
                <p style="color:#CBD5E1; margin:0.6rem 0;">
                    Você acertou <strong>{acertos}/{total_rodada} ({perc_ar:.1f}%)</strong> •
                    Maior Combo: <strong>{st.session_state.get('arena_max_combo', 0)}x</strong> •
                    XP de Arena: <strong>+{xp_arena} XP</strong>
                </p>
            </div>
            """
        )
        if not st.session_state.get("arena_salvo", False):
            if st.button("💾 Salvar Desempenho no Histórico & Somar XP", type="primary", width="stretch", key="btn_arena_save"):
                por_mat = st.session_state.get("arena_por_materia", {})
                for m_app, (tot_m, ac_m) in por_mat.items():
                    db.registrar_questoes(materia=m_app, total_feitas=tot_m, acertos=ac_m, cloud=cloud)
                st.session_state["arena_salvo"] = True
                st.session_state["celebrar_xp"] = (
                    f"🎮 Arena concluída! {acertos}/{total_rodada} ({perc_ar:.1f}%) • Combo máx {st.session_state.get('arena_max_combo', 0)}x!"
                )
                st.rerun()
        else:
            st.success("✅ Resultado salvo no seu histórico, gráficos e Chefão da Semana!")
        return

    q = lista_q[idx]
    respondida = bool(st.session_state.get("arena_respondida", False))
    card_cls = "arena-card"
    if respondida:
        card_cls += " arena-win" if st.session_state.get("arena_ultima_ok") else " arena-loss"

    banca_badge = "🏛️ VUNESP" if q.get("eh_vunesp") else f"📝 {q.get('banca', 'Concurso')}"
    _render_html(
        f"""
        <div class="{card_cls}">
            <div style="font-size:0.78rem; color:#94A3B8; font-weight:700; margin-bottom:0.45rem;">
                {banca_badge} • {q['materia']} • <em>{q['arquivo']}</em>
            </div>
            <div style="font-size:1.02rem; color:#F8FAFC; line-height:1.48; font-weight:500;">
                {q['enunciado']}
            </div>
        </div>
        """
    )

    opcoes = [f"{letra}) {txt}" for letra, txt in q["alternativas"].items()]
    escolha = st.radio(
        "Escolha sua resposta:",
        options=opcoes,
        index=None,
        key=f"arena_radio_{idx}_{q['id']}",
        disabled=respondida,
    )

    if not respondida:
        if st.button("⚡ Confirmar Resposta", type="primary", width="stretch", key=f"arena_conf_{idx}"):
            if not escolha:
                st.warning("Selecione uma alternativa (A a E) antes de confirmar.")
            else:
                letra = escolha.split(")", 1)[0]
                acertou = letra == q["correta"]
                st.session_state["arena_respondida"] = True
                st.session_state["arena_ultima_ok"] = acertou
                st.session_state["arena_ultima_letra"] = letra
                st.session_state["arena_err_salvo"] = False

                por_mat = st.session_state.get("arena_por_materia", {})
                m_app = q.get("materia_app", q["materia"])
                tot_m, ac_m = por_mat.get(m_app, (0, 0))
                por_mat[m_app] = (tot_m + 1, ac_m + (1 if acertou else 0))
                st.session_state["arena_por_materia"] = por_mat

                if acertou:
                    novo_combo = combo + 1
                    ganho = arena.xp_acerto_arena(novo_combo)
                    st.session_state["arena_combo"] = novo_combo
                    st.session_state["arena_max_combo"] = max(
                        int(st.session_state.get("arena_max_combo", 0)), novo_combo
                    )
                    st.session_state["arena_xp"] = xp_arena + ganho
                    st.session_state["arena_acertos"] = acertos + 1
                    _disparar_som("conclusao")
                else:
                    st.session_state["arena_combo"] = 0
                    db.enfileirar_questao_revisao(
                        qid=f"ar_{q['id']}",
                        fonte="arena",
                        materia=m_app,
                        enunciado=q["enunciado"],
                        alternativas=q["alternativas"],
                        correta=q["correta"],
                        explicacao=q.get("comentario", ""),
                        cloud=cloud,
                    )
                    _disparar_som("pausa")
                st.rerun()
    else:
        if st.session_state.get("tocar_som_tipo"):
            components.html(
                render_som_alerta_html(
                    tipo=st.session_state["tocar_som_tipo"],
                    nonce=st.session_state.get("som_nonce", 1),
                ),
                height=0,
            )
            st.session_state["tocar_som_tipo"] = None

        if st.session_state.get("arena_ultima_ok"):
            ganho_ex = arena.xp_acerto_arena(combo)
            st.success(f"✅ **Na mosca!** Gabarito **{q['correta']}** • Combo {combo}x (+{ganho_ex} XP na Arena!)")
        else:
            st.error(
                f"❌ **Quase!** Você marcou **{st.session_state.get('arena_ultima_letra')}**, "
                f"mas o gabarito oficial é **{q['correta']}** (Combo zerado)."
            )

        st.info(f"🐕 **Bizu do Inspetor Caramelo:** {q['comentario']}")

        c_n1, c_n2 = st.columns([0.55, 0.45])
        with c_n1:
            if not st.session_state.get("arena_ultima_ok") and not st.session_state.get("arena_err_salvo"):
                if st.button("📓 Mandar para o Caderno de Erros", width="stretch", key=f"arena_cad_{idx}"):
                    db.registrar_erro_estudo(
                        materia=q.get("materia_app", q["materia"]),
                        erro_pegadinha=f"[Arena {q.get('banca', 'VUNESP')}] {q['enunciado'][:130]}...",
                        correcao=f"Gabarito {q['correta']}: {q['comentario'][:280]}",
                        topico=q["arquivo"],
                        cloud=cloud,
                    )
                    st.session_state["arena_err_salvo"] = True
                    st.toast("Salvo no Caderno de Erros!", icon="📓")
                    st.rerun()
        with c_n2:
            lbl_prox = "🏁 Ver Resultado Final" if (idx + 1) >= total_rodada else "Próxima Questão ➜"
            if st.button(lbl_prox, type="primary", width="stretch", key=f"arena_next_{idx}"):
                st.session_state["arena_idx"] = idx + 1
                st.session_state["arena_respondida"] = False
                st.session_state["arena_ultima_ok"] = None
                st.session_state["arena_ultima_letra"] = None
                st.session_state["arena_err_salvo"] = False
                st.rerun()


def render_simulado_lei_seca(cloud: dict[str, Any] | None = None) -> None:
    """Aba de Simulado interativo de Lei Seca no estilo Vunesp com correção e envio ao Caderno de Erros."""
    st.subheader(f"⚖️ Banco de Questões Estilo Vunesp ({len(bq.QUESTOES_LEI_SECA)} questões)")
    st.caption(
        "Lei Seca pura + Português, Informática e RLM no padrão da banca Vunesp para PC-SP. "
        "Ao finalizar, seus acertos somam **XP, Moedas e dano no Chefão** automaticamente!"
    )

    materias_disp = ["Todas (Simulado Misto Vunesp)", *bq.listar_materias_com_questoes()]
    c_f1, c_f2, c_f3 = st.columns([1.6, 0.9, 1.0], vertical_alignment="bottom")
    with c_f1:
        mat_sim = st.selectbox("Filtrar matéria", options=materias_disp, key="sim_lei_materia")
    with c_f2:
        qtd_sim = st.selectbox(
            "Nº de questões",
            options=[5, 10, 15, 20, 30, len(bq.QUESTOES_LEI_SECA)],
            index=1,
            key="sim_lei_qtd",
        )
    with c_f3:
        if st.button("🎲 Gerar Novo Simulado", type="primary", width="stretch", key="btn_gerar_simulado"):
            st.session_state["sim_questoes"] = bq.gerar_simulado(materia=mat_sim, quantidade=int(qtd_sim))
            st.session_state["sim_corrigido"] = False
            st.session_state["sim_salvo"] = False
            st.session_state["sim_erros_salvos"] = set()
            for k in [k for k in list(st.session_state.keys()) if k.startswith("sim_resp_")]:
                st.session_state.pop(k, None)
            st.rerun()

    if "sim_questoes" not in st.session_state:
        st.session_state["sim_questoes"] = bq.gerar_simulado(materia=mat_sim, quantidade=int(qtd_sim))
        st.session_state["sim_corrigido"] = False
        st.session_state["sim_salvo"] = False
        st.session_state["sim_erros_salvos"] = set()

    questoes = st.session_state["sim_questoes"]
    corrigido = bool(st.session_state.get("sim_corrigido", False))

    if not questoes:
        st.info("Nenhuma questão encontrada para este filtro.")
        return

    st.markdown(f"**Simulado ativo:** {len(questoes)} questão(ões) de Lei Seca")
    st.divider()

    acertos_por_mat: dict[str, list[int]] = {}
    total_acertos = 0

    for idx, q in enumerate(questoes, start=1):
        qid = q["id"]
        st.markdown(
            f"**Questão {idx}/{len(questoes)}** • `{q['materia']}` • *{q['diploma']} — {q['tema']}*"
        )
        st.markdown(q["enunciado"])

        opcoes = [f"{letra}) {texto}" for letra, texto in q["alternativas"].items()]
        escolha = st.radio(
            f"Alternativas da questão {idx}",
            options=opcoes,
            index=None,
            key=f"sim_resp_{qid}",
            label_visibility="collapsed",
            disabled=corrigido,
        )
        letra_marcada = escolha.split(")", 1)[0] if escolha else None

        if corrigido:
            acertou = letra_marcada == q["correta"]
            tot_m, ac_m = acertos_por_mat.get(q["materia"], [0, 0])
            acertos_por_mat[q["materia"]] = [tot_m + 1, ac_m + (1 if acertou else 0)]
            if acertou:
                total_acertos += 1
                st.success(f"✅ **Acertou!** Gabarito: **{q['correta']}**")
            else:
                marc_txt = letra_marcada or "Em branco"
                st.error(f"❌ **Errou** (você marcou: {marc_txt}) — Gabarito oficial: **{q['correta']}**")

            st.info(f"📜 **Lei Seca:** {q['artigo_literal']}\n\n🎯 **Pegadinha Vunesp:** {q['pegadinha']}")

            if not acertou:
                rev_set = st.session_state.setdefault("sim_rev_enqueued", set())
                if qid not in rev_set:
                    db.enfileirar_questao_revisao(
                        qid=f"ls_{qid}",
                        fonte="lei_seca",
                        materia=q["materia"],
                        enunciado=q["enunciado"],
                        alternativas=q["alternativas"],
                        correta=q["correta"],
                        explicacao=f"{q['artigo_literal']} | {q['pegadinha']}",
                        cloud=cloud,
                    )
                    rev_set.add(qid)
                erros_salvos = st.session_state.get("sim_erros_salvos", set())
                if qid in erros_salvos:
                    st.caption("📓 Já enviado ao seu Caderno de Erros!")
                else:
                    if st.button(
                        "📓 Mandar para o Caderno de Erros",
                        key=f"btn_err_sim_{qid}",
                    ):
                        db.registrar_erro_estudo(
                            materia=q["materia"],
                            erro_pegadinha=f"[Lei Seca] {q['tema']}: {q['enunciado'][:110]}...",
                            correcao=f"{q['artigo_literal']} | {q['pegadinha']}",
                            topico=q["diploma"],
                            cloud=cloud,
                        )
                        erros_salvos.add(qid)
                        st.session_state["sim_erros_salvos"] = erros_salvos
                        st.toast("Enviado para o Caderno de Erros!", icon="📓")
                        st.rerun()

        st.markdown("---")

    if not corrigido:
        if st.button("✅ Corrigir Simulado e Resgatar XP", type="primary", width="stretch", key="btn_corrigir_sim"):
            st.session_state["sim_corrigido"] = True
            st.rerun()
    else:
        perc_sim = round((total_acertos / len(questoes)) * 100.0, 1)
        xp_sim = len(questoes) * 2 + total_acertos * 3
        st.success(
            f"🏁 **Resultado do Simulado:** {total_acertos}/{len(questoes)} acertos (**{perc_sim:.1f}%**) • "
            f"Potencial: **+{xp_sim} XP**"
        )
        if not st.session_state.get("sim_salvo", False):
            if st.button(
                "💾 Salvar Resultado no Histórico e Somar XP",
                type="primary",
                width="stretch",
                key="btn_salvar_sim_db",
            ):
                for mat_k, (tot_k, ac_k) in acertos_por_mat.items():
                    db.registrar_questoes(materia=mat_k, total_feitas=tot_k, acertos=ac_k, cloud=cloud)
                st.session_state["sim_salvo"] = True
                st.session_state["celebrar_xp"] = (
                    f"⚖️ Simulado salvo! {total_acertos}/{len(questoes)} ({perc_sim:.1f}%) • +{xp_sim} XP!"
                )
                st.rerun()
        else:
            st.caption("✅ Este simulado já foi contabilizado no seu XP, gráficos e Chefão da Semana!")


def render_trilhas(g: dict, cloud: dict[str, Any] | None = None) -> None:
    """Aba de Cronograma Gamificado baseado nas Trilhas 00 a 18 com prêmios progressivos."""
    resumo = g.get("trilhas_resumo") or db.obter_progresso_trilhas(cloud=cloud)
    st.subheader(
        f"🗺️ Cronograma Gamificado — Trilhas PC-SP ({resumo['trilhas_completas_qtd']}/{resumo['total_trilhas']} trilhas • {resumo['tarefas_concluidas_qtd']}/{resumo['total_tarefas']} tarefas)"
    )
    st.caption(
        f"Cada tarefa concluída rende **+{tr.XP_POR_TAREFA_TRILHA} XP** e **+{tr.MOEDAS_POR_TAREFA_TRILHA} 🪙**. "
        f"Fechar uma trilha inteira dá **+{tr.XP_BONUS_TRILHA_COMPLETA} XP** e **+{tr.MOEDAS_BONUS_TRILHA_COMPLETA} 🪙** + Prêmios de Marco!"
    )

    st.progress(
        min(1.0, resumo["percentual_geral"] / 100.0),
        text=f"Progresso Total do Cronograma: {resumo['percentual_geral']:.1f}% ({resumo['tarefas_concluidas_qtd']} de {resumo['total_tarefas']} tarefas)",
    )

    prox_premio = resumo.get("proximo_premio")
    if prox_premio:
        st.info(
            f"🎁 **Próximo Prêmio:** {prox_premio['icone']} **{prox_premio['titulo']}** "
            f"(+{prox_premio['xp_bonus']} XP e +{prox_premio['moedas_bonus']} 🪙) — "
            f"falta(m) **{prox_premio['faltam_trilhas']} trilha(s)** completa(s)!"
        )
    else:
        st.success("👑 **Todos os Prêmios das Trilhas Desbloqueados!** Você completou 100% do cronograma!")

    # Próxima Tarefa Recomendada
    prox_tar = resumo.get("proxima_tarefa")
    if prox_tar:
        st.markdown("")
        c_px1, c_px2, c_px3 = st.columns([0.62, 0.20, 0.18], vertical_alignment="center")
        with c_px1:
            _render_html(
                f"""
                <div class="quest-card">
                    <div class="quest-head">
                        <span>🎯 Próxima Missão: Trilha {prox_tar['trilha']:02d} • Tarefa #{prox_tar['tarefa']}</span>
                        <span class="quest-xp">{prox_tar['disciplina']} • {prox_tar['tipo']}</span>
                    </div>
                    <div class="quest-desc" style="color:#E2E8F0; margin-top:0.4rem;">{prox_tar['conteudo']}</div>
                </div>
                """
            )
        with c_px2:
            if st.button("✅ Concluir (+20 XP)", type="primary", width="stretch", key="btn_trilha_prox_ok"):
                res_alt = db.alternar_tarefa_trilha(prox_tar["uid"], concluida=True, cloud=cloud)
                if res_alt["fechou_nova_trilha"]:
                    st.session_state["celebrar_xp"] = (
                        f"🏆 Trilha {prox_tar['trilha']:02d} 100% CONCLUÍDA! "
                        f"+{tr.XP_BONUS_TRILHA_COMPLETA} XP e +{tr.MOEDAS_BONUS_TRILHA_COMPLETA} 🪙!"
                    )
                else:
                    st.toast(f"🗺️ Tarefa #{prox_tar['tarefa']} concluída! +20 XP e +5 🪙!", icon="✅")
                st.rerun()
        with c_px3:
            if st.button("⏱️ Usar no Timer", width="stretch", key="btn_trilha_prox_timer"):
                st.session_state["timer_materia"] = prox_tar["materia_app"]
                st.session_state["timer_topico"] = f"Trilha {prox_tar['trilha']:02d} #{prox_tar['tarefa']} - {prox_tar['disciplina']}"
                st.toast(
                    f"Timer preparado com {prox_tar['materia_app']}! Vá para a aba ⏱️ Foco (Timer).",
                    icon="⏱️",
                )

    # Baú de Prêmios das Trilhas
    st.divider()
    st.subheader("🎁 Baú de Prêmios por Avanço nas Trilhas")
    p_cols = st.columns(3)
    for idx_p, prem in enumerate(resumo["premios"]):
        cls_p = "medal-unlocked" if prem["desbloqueado"] else "medal-locked"
        tag_cls = "tag-gold" if prem["desbloqueado"] else "tag-lock"
        tag_txt = (
            f"CONQUISTADO (+{prem['xp_bonus']} XP • +{prem['moedas_bonus']} 🪙)"
            if prem["desbloqueado"]
            else f"🔒 {prem['meta_trilhas']} trilha(s) • +{prem['xp_bonus']} XP"
        )
        with p_cols[idx_p % 3]:
            _render_html(
                f"""
                <div class="medal-card {cls_p}" style="margin-bottom:0.6rem;">
                    <div class="medal-icon">{prem['icone']}</div>
                    <div class="medal-name">{prem['titulo']}</div>
                    <div class="medal-desc">{prem['descricao']}</div>
                    <span class="medal-tag {tag_cls}">{tag_txt}</span>
                </div>
                """
            )

    # Navegação pelas Trilhas 00 a 18
    st.divider()
    st.subheader("📚 Tarefas por Trilha (Trilha 00 a Trilha 18)")
    trilhas_lista = resumo["trilhas"]
    if not trilhas_lista:
        st.warning("Arquivo `trilhas_data.json` não encontrado.")
        return

    # Sugere abrir na trilha da próxima tarefa pendente
    idx_padrao = 0
    if prox_tar:
        for i, tl in enumerate(trilhas_lista):
            if tl["numero"] == prox_tar["trilha"]:
                idx_padrao = i
                break

    labels_trilha = [
        f"{'✅' if tl['completa'] else '📌'} {tl['titulo']} ({tl['concluidas']}/{tl['total']} • {tl['percentual']:.0f}%)"
        for tl in trilhas_lista
    ]
    cf1, cf2, cf3 = st.columns([1.4, 1.0, 0.8])
    with cf1:
        sel_idx = st.selectbox(
            "Selecione a Trilha",
            options=list(range(len(trilhas_lista))),
            index=idx_padrao,
            format_func=lambda i: labels_trilha[i],
            key="sel_trilha_idx",
        )
    trilha_atual = trilhas_lista[sel_idx]
    disciplinas_t = sorted({t["disciplina"] for t in trilha_atual["tarefas"]})
    with cf2:
        filtro_disc = st.selectbox(
            "Filtrar disciplina",
            options=["Todas", *disciplinas_t],
            key="sel_trilha_disc",
        )
    with cf3:
        st.markdown("<div style='height:28px'></div>", unsafe_allow_html=True)
        so_pend = st.checkbox("Só pendentes", value=False, key="chk_trilha_pend")

    st.progress(
        min(1.0, trilha_atual["percentual"] / 100.0),
        text=f"{trilha_atual['titulo']}: {trilha_atual['concluidas']}/{trilha_atual['total']} tarefas ({trilha_atual['percentual']:.1f}%)",
    )

    tarefas_vis = [
        t
        for t in trilha_atual["tarefas"]
        if (filtro_disc == "Todas" or t["disciplina"] == filtro_disc)
        and (not so_pend or not t["concluida"])
    ]
    if not tarefas_vis:
        st.info("Nenhuma tarefa pendente com esse filtro nesta trilha!")
    else:
        for tar in tarefas_vis:
            uid = tar["uid"]
            c_chk, c_txt, c_tm = st.columns([0.08, 0.78, 0.14], vertical_alignment="center")
            with c_chk:
                novo_ok = st.checkbox(
                    "Feito",
                    value=tar["concluida"],
                    key=f"trilha_chk_{uid}",
                    label_visibility="collapsed",
                )
                if novo_ok != tar["concluida"]:
                    res_alt = db.alternar_tarefa_trilha(uid, concluida=novo_ok, cloud=cloud)
                    if res_alt["fechou_nova_trilha"]:
                        st.session_state["celebrar_xp"] = (
                            f"🏆 {trilha_atual['titulo']} 100% CONCLUÍDA! "
                            f"+{tr.XP_BONUS_TRILHA_COMPLETA} XP e +{tr.MOEDAS_BONUS_TRILHA_COMPLETA} 🪙!"
                        )
                    elif novo_ok:
                        st.toast(f"Tarefa #{tar['tarefa']} concluída! +20 XP e +5 🪙", icon="✅")
                    st.rerun()
            with c_txt:
                cls_t = "err-done" if tar["concluida"] else "err-open"
                badge_t = "✅ CONCLUÍDA" if tar["concluida"] else f"📌 TAREFA #{tar['tarefa']}"
                _render_html(
                    f"""
                    <div class="err-card {cls_t}">
                        <div style="font-size:0.76rem; color:#94A3B8; font-weight:700;">
                            {badge_t} • {tar['disciplina']} • {tar['tipo']}
                        </div>
                        <div style="color:#F8FAFC; font-size:0.9rem; margin-top:2px;">
                            {tar['conteudo']}
                        </div>
                    </div>
                    """
                )
            with c_tm:
                if st.button("⏱️ Timer", key=f"trilha_tm_{uid}", width="stretch"):
                    st.session_state["timer_materia"] = tar["materia_app"]
                    st.session_state["timer_topico"] = f"Trilha {tar['trilha']:02d} #{tar['tarefa']} - {tar['disciplina']}"
                    st.toast(f"Timer preparado com {tar['materia_app']}!", icon="⏱️")


def render_revisao_espacada(cloud: dict[str, Any] | None = None) -> None:
    """Fila de Revisão Espaçada Automática (1d -> 7d -> 15d -> 30d) com questões erradas."""
    pendentes = db.listar_revisoes_questoes(apenas_pendentes=True, cloud=cloud)
    todas_fila = db.listar_revisoes_questoes(apenas_pendentes=False, cloud=cloud)

    st.subheader(f"🧠 Revisão Espaçada do Dia ({len(pendentes)} pendente(s))")
    st.caption(
        "Toda questão que você erra na **Arena**, no **Simulado Lei Seca** ou no **Simulado Geral** "
        "entra automaticamente aqui nos intervalos **1d → 7d → 15d → 30d**. Acertou na revisão, avança o ciclo e ganha XP!"
    )

    c_r1, c_r2, c_r3 = st.columns(3)
    c_r1.metric("📌 Pendentes Hoje", len(pendentes))
    c_r2.metric("📚 Total na Fila", len(todas_fila))
    dominadas = sum(1 for item in todas_fila if item["etapa_dias"] >= 15)
    c_r3.metric("🏅 Consolidadas (15d+)", dominadas)

    if not pendentes:
        st.success(
            "🎉 Nenhuma revisão pendente para hoje! Continue errando menos ou pratique na Arena para alimentar sua memória de longo prazo."
        )
        return

    item = pendentes[0]
    st.markdown("---")
    st.info(
        f"**Matéria:** {item['materia']} • **Ciclo atual:** {item['etapa_dias']} dia(s) • "
        f"**Acertos seguidos:** {item['acertos_seguidos']}"
    )
    st.markdown(f"**{item['enunciado']}**")

    opcoes = [f"{letra}) {txt}" for letra, txt in (item.get("alternativas") or {}).items()]
    escolha = st.radio(
        "Sua resposta na revisão:",
        options=opcoes,
        index=None,
        key=f"rev_radio_{item['id']}_{item['etapa_dias']}",
    )
    if st.button("✅ Conferir Revisão", type="primary", width="stretch", key=f"btn_rev_ok_{item['id']}"):
        if not escolha:
            st.warning("Selecione uma alternativa antes de conferir.")
        else:
            letra = escolha.split(")", 1)[0]
            acertou = letra == item["correta"]
            res = db.registrar_resposta_revisao(item["id"], acertou=acertou, cloud=cloud)
            if acertou:
                st.toast(
                    f"🧠 Acertou! Próxima revisão em {res['etapa_dias']} dias ({res['proxima_revisao']}). +5 XP!",
                    icon="✅",
                )
            else:
                st.toast(
                    f"🔄 Errou na revisão (gabarito {item['correta']}). Ciclo reiniciado para amanhã (1 dia)!",
                    icon="⚠️",
                )
            if item.get("explicacao"):
                st.session_state["ultima_explicacao_rev"] = (
                    acertou,
                    item["correta"],
                    item["explicacao"],
                )
            st.rerun()

    if "ultima_explicacao_rev" in st.session_state:
        ok_u, gab_u, exp_u = st.session_state.pop("ultima_explicacao_rev")
        if ok_u:
            st.success(f"✅ Última revisão correta (Gabarito {gab_u})! {exp_u}")
        else:
            st.error(f"❌ Gabarito da última revisão: **{gab_u}** — {exp_u}")


def render_simulado_geral(cloud: dict[str, Any] | None = None) -> None:
    """Simulado Geral Oficial PC-SP (80 questões cronometradas, gabarito ao final e nota de corte)."""
    st.subheader("🏆 Simulado Geral Oficial PC-SP (Padrão Vunesp)")
    st.caption(
        "Prova completa proporcional ao edital (Português, Direito, Criminologia, Informática e RLM) "
        "com **cronômetro regressivo**, comparação com **nota de corte (60%)** e envio automático dos erros para a Revisão Espaçada."
    )

    cs1, cs2 = st.columns([1.2, 1.0], vertical_alignment="bottom")
    with cs1:
        qtd_sg = st.selectbox(
            "Tamanho do Simulado",
            options=[80, 40, 20],
            index=0,
            format_func=lambda n: f"{n} questões ({'4h00 - Oficial' if n == 80 else ('2h00 - Meio Turno' if n == 40 else '1h00 - Express')})",
            key="sg_qtd_sel",
        )
    with cs2:
        if st.button("🚀 Iniciar Novo Simulado Geral", type="primary", width="stretch", key="btn_sg_start"):
            qs = sg.montar_simulado_geral(total_questoes=int(qtd_sg))
            dur_seg = int(round((int(qtd_sg) / 80.0) * sg.DURACAO_PADRAO_MINUTOS * 60))
            st.session_state["sg_questoes"] = qs
            st.session_state["sg_inicio_ts"] = time.time()
            st.session_state["sg_duracao_seg"] = dur_seg
            st.session_state["sg_finalizado"] = False
            st.session_state["sg_salvo"] = False
            st.session_state["sg_respostas"] = {}
            st.rerun()

    if "sg_questoes" not in st.session_state:
        st.info("Clique em **🚀 Iniciar Novo Simulado Geral** acima para gerar sua prova cronometrada.")
        return

    questoes = st.session_state["sg_questoes"]
    finalizado = bool(st.session_state.get("sg_finalizado", False))
    inicio_ts = float(st.session_state.get("sg_inicio_ts", time.time()))
    duracao_seg = int(st.session_state.get("sg_duracao_seg", 14400))
    restante = max(0, duracao_seg - int(time.time() - inicio_ts))
    hrs, rem = divmod(restante, 3600)
    mins, segs = divmod(rem, 60)

    c_m1, c_m2, c_m3 = st.columns(3)
    c_m1.metric("📝 Questões na Prova", len(questoes))
    c_m2.metric("⏳ Tempo Restante", f"{hrs:02d}:{mins:02d}:{segs:02d}" if not finalizado else "Encerrada")
    respostas: dict[str, str | None] = st.session_state.setdefault("sg_respostas", {})
    respondidas_qtd = sum(1 for q in questoes if respostas.get(q["id"]))
    c_m3.metric("✍️ Respondidas", f"{respondidas_qtd}/{len(questoes)}")

    if not finalizado:
        blocos_disp = ["Todas", *sorted({q.get("bloco_edital", q["materia_app"]) for q in questoes})]
        bloco_filtro = st.selectbox("Filtrar por Bloco da Prova", options=blocos_disp, key="sg_bloco_flt")
        for idx_q, q in enumerate(questoes, start=1):
            bloco_q = q.get("bloco_edital", q["materia_app"])
            if bloco_filtro != "Todas" and bloco_q != bloco_filtro:
                continue
            qid = q["id"]
            st.markdown(f"**{idx_q:02d}. [{bloco_q} • {q['materia']}]** {q['enunciado']}")
            opcoes = [f"{letra}) {txt}" for letra, txt in q["alternativas"].items()]
            atual_letra = respostas.get(qid)
            idx_op = next((i for i, o in enumerate(opcoes) if o.startswith(f"{atual_letra})")), None)
            esc = st.radio(
                f"Resposta questão {idx_q}",
                options=opcoes,
                index=idx_op,
                key=f"sg_rad_{qid}",
                label_visibility="collapsed",
            )
            respostas[qid] = esc.split(")", 1)[0] if esc else None
            st.markdown("---")

        if st.button("🏁 Entregar Prova e Ver Nota de Corte", type="primary", width="stretch", key="btn_sg_finish"):
            st.session_state["sg_finalizado"] = True
            av = sg.avaliar_simulado_geral(questoes, respostas)
            for err in av["erradas"]:
                db.enfileirar_questao_revisao(
                    qid=err["id"],
                    fonte="simulado_geral",
                    materia=err.get("materia_app", err["materia"]),
                    enunciado=err["enunciado"],
                    alternativas=err["alternativas"],
                    correta=err["correta"],
                    explicacao=err.get("explicacao", ""),
                    cloud=cloud,
                )
            st.rerun()
    else:
        av = sg.avaliar_simulado_geral(questoes, respostas)
        if av["aprovado_corte"]:
            st.success(
                f"🎉 **APROVADO NA NOTA DE CORTE!** Você acertou **{av['acertos']}/{av['total']} ({av['percentual']:.1f}%)** "
                f"(Corte: {av['nota_corte']:.0f}%). Todas as erradas já foram para a **Revisão Espaçada**!"
            )
        else:
            st.warning(
                f"📊 **Resultado Final:** **{av['acertos']}/{av['total']} ({av['percentual']:.1f}%)** "
                f"(Meta de corte: {av['nota_corte']:.0f}%). As {len(av['erradas'])} questões erradas já entraram na **Revisão Espaçada**!"
            )

        st.markdown("**📈 Desempenho por Bloco:**")
        cols_b = st.columns(min(5, max(1, len(av["blocos"]))))
        for i_b, b in enumerate(av["blocos"]):
            with cols_b[i_b % len(cols_b)]:
                st.metric(b["bloco"], f"{b['percentual']:.0f}%", f"{b['acertos']}/{b['total']}")

        if not st.session_state.get("sg_salvo", False):
            if st.button(
                f"💾 Salvar Simulado no Histórico (+{av['xp_potencial']} XP)",
                type="primary",
                width="stretch",
                key="btn_sg_save",
            ):
                for mat_app, (tot_m, ac_m) in av["por_materia_app"].items():
                    db.registrar_questoes(materia=mat_app, total_feitas=tot_m, acertos=ac_m, cloud=cloud)
                st.session_state["sg_salvo"] = True
                st.session_state["celebrar_xp"] = (
                    f"🏆 Simulado Geral salvo! {av['acertos']}/{av['total']} ({av['percentual']:.1f}%)"
                )
                st.rerun()
        else:
            st.caption("✅ Simulado Geral já contabilizado no seu histórico, gráficos e Chefão da Semana!")

        with st.expander(f"🔎 Gabarito Comentado das Questões Erradas ({len(av['erradas'])})"):
            for err in av["erradas"]:
                st.error(
                    f"**[{err['materia']}]** {err['enunciado']}\n\n"
                    f"Você marcou: **{err['marcada']}** • Gabarito: **{err['correta']}**"
                )
                if err.get("explicacao"):
                    st.info(err["explicacao"])
                st.markdown("---")


def render_prova_escrita(cloud: dict[str, Any] | None = None) -> None:
    """Treino de Prova Escrita / Discursiva no padrão Vunesp para Investigador e Escrivão."""
    st.subheader("✍️ Treino de Prova Escrita / Discursiva (Vunesp)")
    st.caption(
        "Pratique questões dissertativas de Investigador e Escrivão, cronometre sua redação jurídica, "
        "compare com o **Espelho de Correção** e faça sua autoavaliação por critérios para ganhar XP."
    )

    lista_d = pe.listar_discursivas()
    labels_d = [f"{d['materia']} — {d['titulo']} ({d['tempo_min']} min)" for d in lista_d]
    idx_d = st.selectbox(
        "Escolha a Questão Discursiva",
        options=list(range(len(lista_d))),
        format_func=lambda i: labels_d[i],
        key="pe_sel_idx",
    )
    q = lista_d[idx_d]
    qid = q["id"]

    st.info(f"📋 **Cargo:** {q['cargo']} • **Matéria:** {q['materia']} • **Tempo sugerido:** {q['tempo_min']} min")
    st.markdown(q["enunciado"])

    resposta_txt = st.text_area(
        "Escreva sua resposta fundamentada:",
        height=210,
        placeholder="Estruture em tópicos (a, b, c...) citando o artigo de lei e a tese jurídica com objetividade...",
        key=f"pe_txt_{qid}",
    )

    if st.button("🔎 Revelar Espelho de Correção", type="primary", key=f"btn_pe_esp_{qid}"):
        st.session_state[f"pe_show_{qid}"] = True

    if st.session_state.get(f"pe_show_{qid}", False):
        st.markdown("---")
        kw = pe.analisar_palavras_chave_resposta(q, resposta_txt)
        if resposta_txt.strip():
            st.info(
                f"🔍 **Detector de Termos Jurídicos:** Você citou **{len(kw['encontradas'])}** "
                f"termo(s)-chave ({kw['percentual_termos']:.0f}%): "
                f"{', '.join(kw['encontradas']) if kw['encontradas'] else 'nenhum ainda'}."
                + (
                    f" • **Faltaram:** {', '.join(kw['faltantes'])}"
                    if kw["faltantes"]
                    else " • 🎉 Cobriu todos os termos essenciais!"
                )
            )
        st.success(f"📜 **Espelho Oficial de Correção:**\n\n{q['espelho_correcao']}")
        st.markdown("**✅ Checklist de Autoavaliação (marque os pontos que você acertou):**")
        marcados: list[bool] = []
        for idx_c, (desc_c, peso_c) in enumerate(q["criterios"]):
            marcados.append(
                st.checkbox(f"{desc_c} ({peso_c} pts)", key=f"pe_chk_{qid}_{idx_c}")
            )

        res_d = pe.calcular_nota_discursiva(q, marcados)
        st.metric("Nota na Autoavaliação", f"{res_d['nota']}/100", "Aprovado (60+)" if res_d["aprovado"] else "Abaixo de 60")

        if st.button(
            f"💾 Registrar Treino Discursivo (+{res_d['xp']} XP)",
            type="primary",
            width="stretch",
            disabled=not resposta_txt.strip(),
            key=f"btn_pe_save_{qid}",
        ):
            db.registrar_sessao(
                materia=q["materia"],
                duracao_minutos=int(q["tempo_min"]),
                tipo_sessao="Normal",
                concluida=True,
                cloud=cloud,
            )
            st.session_state["celebrar_xp"] = (
                f"✍️ Prova Escrita '{q['titulo']}' registrada! Nota {res_d['nota']}/100 • +{q['tempo_min'] * 2} XP!"
            )
            st.rerun()


def render_flashcards(cloud: dict[str, Any] | None = None) -> None:
    """Modo Flashcards PC-SP para memorização rápida de prazos, súmulas e pegadinhas."""
    st.subheader("⚡ Flashcards PC-SP — Memorização Relâmpago")
    st.caption(
        "Treine prazos do Inquérito, Lei Seca, Crase, Atalhos de Informática e RLM. "
        "Clique em **Virar Cartão** para conferir a resposta e o macete da Vunesp."
    )

    cf1, cf2 = st.columns([1.4, 1.0], vertical_alignment="bottom")
    with cf1:
        mat_fc = st.selectbox("Matéria dos Cartões", options=fc.listar_materias_flashcards(), key="fc_mat_sel")
    with cf2:
        if st.button("🔀 Embaralhar Cartões", type="primary", width="stretch", key="btn_fc_shuffle"):
            st.session_state["fc_lista"] = fc.sortear_flashcards(materia=mat_fc)
            st.session_state["fc_idx"] = 0
            st.session_state["fc_virado"] = False
            st.session_state["fc_acertos"] = 0
            st.rerun()

    if "fc_lista" not in st.session_state or st.session_state.get("fc_mat_last") != mat_fc:
        st.session_state["fc_lista"] = fc.sortear_flashcards(materia=mat_fc)
        st.session_state["fc_mat_last"] = mat_fc
        st.session_state["fc_idx"] = 0
        st.session_state["fc_virado"] = False
        st.session_state["fc_acertos"] = 0

    lista = st.session_state["fc_lista"]
    if not lista:
        st.info("Nenhum flashcard encontrado para esta matéria.")
        return

    idx = int(st.session_state.get("fc_idx", 0))
    if idx >= len(lista):
        ac_fc = int(st.session_state.get("fc_acertos", 0))
        st.success(f"🏁 **Baralho Concluído!** Você dominou **{ac_fc}/{len(lista)}** cartões!")
        if st.button("🔁 Recomeçar Baralho", type="primary", key="btn_fc_restart"):
            st.session_state["fc_lista"] = fc.sortear_flashcards(materia=mat_fc)
            st.session_state["fc_idx"] = 0
            st.session_state["fc_virado"] = False
            st.session_state["fc_acertos"] = 0
            st.rerun()
        return

    card = lista[idx]
    st.progress(min(1.0, idx / float(len(lista))), text=f"Cartão {idx + 1} de {len(lista)} • {card['materia']}")
    st.markdown(
        f"""
        <div class="arena-card" style="text-align:center; padding: 1.5rem 1.2rem;">
            <div style="font-size:0.8rem; color:#94A3B8; font-weight:700; margin-bottom:0.6rem;">
                ⚡ FLASHCARD • {card['materia'].upper()}
            </div>
            <div style="font-size:1.12rem; color:#F8FAFC; font-weight:600; line-height:1.45;">
                {card['frente']}
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not st.session_state.get("fc_virado", False):
        if st.button("🔄 Virar Cartão (Ver Resposta)", type="primary", width="stretch", key=f"fc_flip_{idx}"):
            st.session_state["fc_virado"] = True
            st.rerun()
    else:
        st.success(f"📜 **Resposta:** {card['verso']}")
        st.info(f"🎯 **Macete Vunesp:** {card['macete']}")
        b1, b2 = st.columns(2)
        with b1:
            if st.button("✅ Dominei (+5 XP)", type="primary", width="stretch", key=f"fc_ok_{idx}"):
                mat_app = arena.MAPA_MATERIA_APP.get(card["materia"], card["materia"])
                db.registrar_questoes(materia=mat_app, total_feitas=1, acertos=1, cloud=cloud)
                st.session_state["fc_acertos"] = int(st.session_state.get("fc_acertos", 0)) + 1
                st.session_state["fc_idx"] = idx + 1
                st.session_state["fc_virado"] = False
                st.rerun()
        with b2:
            if st.button("🔄 Preciso Revisar", width="stretch", key=f"fc_err_{idx}"):
                st.session_state["fc_idx"] = idx + 1
                st.session_state["fc_virado"] = False
                st.rerun()


def render_sala_de_aula(g: dict, cloud: dict[str, Any] | None = None) -> None:
    """Aba Sala de Aula — 116 aulas estruturadas por matéria, busca global, anotações e Arena integrada."""
    resumo = g.get("sala_resumo") or db.obter_progresso_sala(cloud=cloud)
    anotacoes = db.obter_anotacoes_aulas(cloud=cloud)
    st.subheader(
        f"🎓 Sala de Aula PC-SP — {resumo['concluidas_qtd']}/{resumo['total_aulas']} aulas concluídas ({resumo['percentual_geral']:.1f}%)"
    )
    st.caption(
        f"Roteiro completo de aulas organizado a partir dos seus **116 materiais**. "
        f"Cada aula concluída rende **+{sala.XP_POR_AULA} XP** e **+{sala.MOEDAS_POR_AULA} 🪙 Moedas Táticas**."
    )
    st.progress(
        min(1.0, resumo["percentual_geral"] / 100.0),
        text=f"Progresso na Sala de Aula: {resumo['percentual_geral']:.1f}% ({resumo['concluidas_qtd']} de {resumo['total_aulas']} aulas)",
    )

    blocos = resumo["por_materia"]
    if not blocos:
        st.info("Nenhuma aula encontrada em `sala_de_aula_data.json`.")
        return

    st.markdown("")
    labels_mat = [
        f"{'✅' if b['percentual'] >= 100 else '📘'} {b['materia']} ({b['concluidas']}/{b['total']} • {b['percentual']:.0f}%)"
        for b in blocos
    ]
    cs1, cs2 = st.columns([1.25, 1.0])
    with cs1:
        idx_mat = st.selectbox(
            "Escolha a Matéria",
            options=list(range(len(blocos))),
            format_func=lambda i: labels_mat[i],
            key="sala_sel_mat",
        )
    with cs2:
        busca_aula = st.text_input(
            "🔎 Busca Global nas 116 aulas",
            placeholder="Ex.: Inquérito, Crase, Excel, Improbidade...",
            key="sala_busca_in",
        ).strip().lower()

    bloco_atual = blocos[idx_mat]
    if busca_aula:
        todas_aulas = [a for b in blocos for a in b["aulas"]]
        aulas_filtradas = [
            a
            for a in todas_aulas
            if busca_aula in a["titulo"].lower()
            or busca_aula in a["materia"].lower()
            or busca_aula in (a.get("conteudo") or "").lower()
            or any(busca_aula in t.lower() for t in a["topicos"])
        ]
        st.info(f"🔎 Encontradas **{len(aulas_filtradas)} aula(s)** em todo o curso para **'{busca_aula}'**.")
    else:
        st.info(f"🐕 **Orientação do Inspetor Caramelo ({bloco_atual['materia']}):** {bloco_atual['dica']}")
        st.progress(min(1.0, bloco_atual["percentual"] / 100.0))
        aulas_filtradas = bloco_atual["aulas"]

    if not aulas_filtradas:
        st.warning("Nenhuma aula encontrada com esse filtro.")
        return

    for idx_a, aula in enumerate(aulas_filtradas):
        aid = aula["id"]
        status_ic = "✅" if aula["concluida"] else "📖"
        pags_txt = f" • {aula['paginas']} págs." if aula.get("paginas") else ""
        mat_prefix = f"[{aula['materia']}] " if busca_aula else ""
        exp_title = f"{status_ic} {mat_prefix}Aula {aula['ordem']:02d} — {aula['titulo']}{pags_txt}"
        with st.expander(exp_title, expanded=(idx_a == 0 and not busca_aula)):
            if aula.get("conteudo"):
                st.markdown(aula["conteudo"])
            else:
                st.markdown("**📌 Tópicos desta aula:**")
                for top in aula["topicos"]:
                    st.markdown(f"- {top}")

            st.markdown("---")
            nota_atual = anotacoes.get(aid, "")
            nova_nota = st.text_area(
                "📝 Minhas Anotações / Bizus desta Aula",
                value=nota_atual,
                height=90,
                placeholder="Anote artigos importantes, prazos ou macetes desta aula...",
                key=f"sala_nota_{aid}",
            )
            if st.button("💾 Salvar Anotação", key=f"sala_save_nota_{aid}"):
                db.salvar_anotacao_aula(aid, nova_nota, cloud=cloud)
                st.toast("📝 Anotação salva!", icon="✅")
                st.rerun()

            st.markdown("")
            ca_1, ca_2, ca_3, ca_4 = st.columns(4)
            with ca_1:
                lbl_ok = "↩️ Desmarcar" if aula["concluida"] else "✅ Concluir (+15 XP)"
                btn_type = "secondary" if aula["concluida"] else "primary"
                if st.button(lbl_ok, type=btn_type, width="stretch", key=f"sala_ok_{aid}"):
                    db.alternar_aula_sala(aid, concluida=not aula["concluida"], cloud=cloud)
                    if not aula["concluida"]:
                        st.toast(f"🎓 Aula '{aula['titulo']}' concluída! +15 XP e +5 🪙!", icon="✅")
                    st.rerun()
            with ca_2:
                if st.button("⚔️ Questões desta Aula", width="stretch", key=f"sala_q_{aid}"):
                    qs_aula = arena.sortear_desafio_por_aula(
                        arquivo_pdf=aula.get("arquivo", ""),
                        materia=aula["materia"],
                        quantidade=10,
                    )
                    if qs_aula:
                        st.session_state["arena_questoes"] = qs_aula
                        st.session_state["arena_idx"] = 0
                        st.session_state["arena_combo"] = 0
                        st.session_state["arena_max_combo"] = 0
                        st.session_state["arena_xp"] = 0
                        st.session_state["arena_acertos"] = 0
                        st.session_state["arena_respondida"] = False
                        st.session_state["arena_ultima_ok"] = None
                        st.session_state["arena_ultima_letra"] = None
                        st.session_state["arena_salvo"] = False
                        st.session_state["arena_por_materia"] = {}
                        st.session_state["arena_err_salvo"] = False
                        st.session_state["nav_secao"] = "🎮 Arena & Revisão"
                        st.toast(f"⚔️ {len(qs_aula)} questões de '{aula['titulo']}' carregadas na Arena!", icon="🎮")
                        st.rerun()
                    else:
                        st.warning("Ainda não há questões vinculadas a esta aula.")
            with ca_3:
                if st.button("⏱️ Estudar no Timer", width="stretch", key=f"sala_tm_{aid}"):
                    st.session_state["timer_materia"] = aula["materia_app"]
                    st.session_state["timer_topico"] = aula["titulo"]
                    st.session_state["nav_secao"] = "⏱️ Foco (Timer)"
                    st.toast(f"Timer preparado: {aula['materia_app']} — {aula['titulo']}!", icon="⏱️")
                    st.rerun()
            with ca_4:
                if st.button("🧠 Agendar Revisões", width="stretch", key=f"sala_rev_{aid}"):
                    db.agendar_revisoes_sessao(
                        materia=aula["materia_app"],
                        topico=aula["titulo"],
                        cloud=cloud,
                    )
                    st.toast(f"Revisões 24h/7d/30d agendadas para '{aula['titulo']}'!", icon="🧠")


def render_edital(cloud: dict[str, Any] | None = None) -> None:
    edital = db.obter_progresso_edital(cloud=cloud)
    st.subheader(
        f"📋 Edital Verticalizado PC-SP — {edital['concluidos_qtd']}/{edital['total_topicos']} tópicos ({edital['percentual']:.1f}%)"
    )
    st.caption(
        "Marque cada tópico oficial de Investigador & Escrivão (Vunesp) conforme dominar. "
        "Cada tópico concluído rende **+10 XP** na sua patente!"
    )
    st.progress(
        min(1.0, edital["percentual"] / 100.0),
        text=f"Cobertura total do edital PC-SP: {edital['percentual']:.1f}% ({edital['concluidos_qtd']} de {edital['total_topicos']} tópicos)",
    )

    st.markdown("")
    for idx_m, bloco in enumerate(edital["por_materia"]):
        mat = bloco["materia"]
        perc = bloco["percentual"]
        icone_status = "✅" if perc >= 100.0 else ("🔥" if perc > 0 else "📘")
        titulo_exp = f"{icone_status} {mat} — {bloco['concluidos']}/{bloco['total']} ({perc:.0f}%)"
        with st.expander(titulo_exp, expanded=(idx_m == 0)):
            st.progress(min(1.0, perc / 100.0))
            for top in bloco["topicos"]:
                chk_key = f"edital_chk_{top['id']}"
                novo_estado = st.checkbox(
                    top["titulo"],
                    value=top["concluido"],
                    key=chk_key,
                )
                if novo_estado != top["concluido"]:
                    db.alternar_topico_edital(top["id"], concluido=novo_estado, cloud=cloud)
                    if novo_estado:
                        st.toast(f"📋 +10 XP! Tópico dominado em {mat}!", icon="✅")
                    st.rerun()


def render_conquistas(g: dict, cloud: dict[str, Any] | None = None) -> None:
    # === LOJINHA 3D DO INSPETOR CARAMELO & ESCUDOS ===
    st.subheader(f"🛒 Lojinha 3D do Inspetor Caramelo — Saldo: 🪙 {g['moedas_saldo']} Moedas Táticas")
    st.caption(
        "Ganhe Moedas estudando (+1 🪙 a cada 5 XP) e concluindo Revisões Espaçadas (+15 🪙 cada). "
        "Os acessórios equipados aparecem imediatamente no mascote 3D lá no topo!"
    )

    comprados = set(g.get("itens_comprados", []))
    equipados = set(g.get("itens_equipados", []))
    escudos = int(g.get("escudos_ofensiva", 0))

    shop_cols = st.columns(len(db.ITENS_LOJA))
    for idx, item in enumerate(db.ITENS_LOJA):
        item_id = item["id"]
        ja_tem = item_id in comprados
        equipado = item_id in equipados
        card_cls = "shop-equipped" if equipado else ""
        with shop_cols[idx]:
            status_tag = ""
            if item["tipo"] == "escudo":
                status_tag = f'<span class="medal-tag tag-ok">ESTOQUE: {escudos}/{db.MAX_ESCUDOS_OFENSIVA}</span>'
            elif equipado:
                status_tag = '<span class="medal-tag tag-gold">✅ EQUIPADO NO 3D</span>'
            elif ja_tem:
                status_tag = '<span class="medal-tag tag-ok">DESBLOQUEADO</span>'
            else:
                status_tag = f'<span class="medal-tag tag-lock">🪙 {item["preco"]} moedas</span>'

            st.markdown(
                f"""
                <div class="shop-card {card_cls}">
                    <div class="medal-icon">{item['icone']}</div>
                    <div class="medal-name">{item['nome']}</div>
                    <div class="medal-desc">{item['descricao']}</div>
                    {status_tag}
                </div>
                """,
                unsafe_allow_html=True,
            )

            if item["tipo"] == "escudo":
                pode_comprar = g["moedas_saldo"] >= item["preco"] and escudos < db.MAX_ESCUDOS_OFENSIVA
                if st.button(
                    f"Comprar ({item['preco']} 🪙)",
                    key=f"shop_buy_{item_id}",
                    disabled=not pode_comprar,
                    width="stretch",
                ):
                    try:
                        db.comprar_item_loja(item_id, cloud=cloud)
                        st.session_state["celebrar_xp"] = "🛡️ Escudo de Ofensiva adicionado ao seu inventário!"
                        st.rerun()
                    except ValueError as exc:
                        st.error(str(exc))
            elif ja_tem:
                lbl_eq = "Desequipar" if equipado else "Equipar no 3D"
                if st.button(lbl_eq, key=f"shop_eq_{item_id}", width="stretch"):
                    db.alternar_equipar_item(item_id, cloud=cloud)
                    st.rerun()
            else:
                pode_comprar = g["moedas_saldo"] >= item["preco"]
                if st.button(
                    f"Desbloquear ({item['preco']} 🪙)",
                    key=f"shop_buy_{item_id}",
                    type="primary" if pode_comprar else "secondary",
                    disabled=not pode_comprar,
                    width="stretch",
                ):
                    try:
                        db.comprar_item_loja(item_id, cloud=cloud)
                        st.session_state["celebrar_xp"] = f"{item['icone']} {item['nome']} equipado no Inspetor Caramelo 3D!"
                        st.rerun()
                    except ValueError as exc:
                        st.error(str(exc))

    st.divider()
    st.subheader(
        f"🏆 Sala de Troféus & Medalhas ({g['medalhas_desbloqueadas']}/{g['total_medalhas']} desbloqueadas)"
    )

    medalhas = g["medalhas"]
    for linha in range(0, len(medalhas), 4):
        cols = st.columns(4)
        for idx, med in enumerate(medalhas[linha : linha + 4]):
            cls = "medal-unlocked" if med["desbloqueada"] else "medal-locked"
            tag_cls = "tag-ok" if med["desbloqueada"] else "tag-lock"
            tag_txt = "DESBLOQUEADA" if med["desbloqueada"] else "🔒 BLOQUEADA"
            with cols[idx]:
                st.markdown(
                    f"""
                    <div class="medal-card {cls}">
                        <div class="medal-icon">{med['icone']}</div>
                        <div class="medal-name">{med['titulo']}</div>
                        <div class="medal-desc">{med['descricao']}</div>
                        <span class="medal-tag {tag_cls}">{tag_txt}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        st.markdown("")

    st.divider()
    st.subheader("🎖️ Trilha de Patentes — Carreira PC-SP")
    linhas_patentes = []
    for niv, xp_min, nome, icone in db.PATENTES_PCSP:
        if g["nivel"] > niv:
            status = "✅ Conquistada"
        elif g["nivel"] == niv:
            status = "⭐ Patente Atual"
        else:
            status = f"🔒 Faltam {xp_min - g['xp_total']} XP"
        linhas_patentes.append(
            {
                "Nível": f"Nível {niv}",
                "Patente": f"{icone} {nome}",
                "XP Necessário": f"{xp_min:,} XP",
                "Status": status,
            }
        )
    st.dataframe(pd.DataFrame(linhas_patentes), width="stretch", hide_index=True)


def main() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    sb_cfg = _obter_config_supabase()
    cloud: dict[str, Any] | None = None
    if sb_cfg is not None:
        sb_url, sb_key, allowed_email = sb_cfg
        cloud = st.session_state.get("cloud_session")
        if not cloud:
            _render_tela_login_nuvem(sb_url, sb_key, allowed_email)
            return

    db.init_db(cloud=cloud)
    _init_timer_state()

    if st.session_state.get("celebrar_xp"):
        st.balloons()
        st.toast(st.session_state["celebrar_xp"], icon="🎉")
        st.session_state["celebrar_xp"] = None

    if st.session_state.get("aviso_limpeza"):
        st.toast(st.session_state["aviso_limpeza"], icon="🗑️")
        st.session_state["aviso_limpeza"] = None
        st.session_state["confirmar_limpeza_dados"] = False
        for k in [
            k
            for k in list(st.session_state.keys())
            if k.startswith("edital_chk_") or k.startswith("trilha_chk_")
        ]:
            st.session_state.pop(k, None)

    if cloud is not None:
        c_info, c_sync, c_sair = st.columns([0.70, 0.16, 0.14], vertical_alignment="center")
        with c_info:
            st.markdown(
                f'<div class="cloud-bar"><span>☁️ <strong>Modo Turbo na Nuvem</strong> • '
                f'{cloud.get("user_email", "")}</span><span>📱 Celular + PC</span></div>',
                unsafe_allow_html=True,
            )
        with c_sync:
            if st.button("🔄 Sincronizar", width="stretch", key="btn_sync_nuvem"):
                sb.invalidar_cache(cloud)
                st.toast("Dados atualizados da nuvem!", icon="☁️")
                st.rerun()
        with c_sair:
            if st.button("🚪 Sair", width="stretch", key="btn_logout_nuvem"):
                sb.sign_out(cloud)
                st.session_state.pop("cloud_session", None)
                for k in [
                    k
                    for k in list(st.session_state.keys())
                    if k.startswith("edital_chk_") or k.startswith("trilha_chk_")
                ]:
                    st.session_state.pop(k, None)
                st.rerun()

    try:
        gamificacao = db.obter_gamificacao(cloud=cloud)
    except sb.SupabaseError as exc:
        if exc.status_code == 401 and cloud is not None:
            st.session_state.pop("cloud_session", None)
            st.warning("Sua sessão expirou. Entre novamente para continuar.")
            st.rerun()
        st.error(f"Erro ao sincronizar com a nuvem: {exc}")
        return

    render_game_hud(gamificacao, cloud=cloud)

    secoes = [
        "📊 Dashboard & Chefe",
        "🎓 Sala de Aula (116 Aulas)",
        "🗺️ Cronograma (Trilhas)",
        "🎮 Arena & Revisão",
        "📝 Simulados & Discursiva",
        "⏱️ Foco (Timer)",
        "📓 Questões & Erros",
        "📋 Edital PC-SP",
        "🏆 Loja 3D & Conquistas",
    ]
    if st.session_state.get("nav_secao") not in secoes:
        st.session_state["nav_secao"] = secoes[0]

    def _sync_nav(source_key: str) -> None:
        val = st.session_state.get(source_key)
        if val in secoes:
            st.session_state["nav_secao"] = val
            st.session_state["nav_sidebar_radio"] = val
            st.session_state["nav_top_select"] = val

    st.session_state["nav_sidebar_radio"] = st.session_state["nav_secao"]
    st.session_state["nav_top_select"] = st.session_state["nav_secao"]

    with st.sidebar:
        st.markdown("### 🧭 Navegação")
        st.caption(
            f"{gamificacao['icone_patente']} **{gamificacao['patente']}** • "
            f"⚡ {gamificacao['xp_total']} XP • 🪙 {gamificacao['moedas_saldo']}"
        )
        st.radio(
            "Ir para:",
            options=secoes,
            key="nav_sidebar_radio",
            on_change=_sync_nav,
            args=("nav_sidebar_radio",),
        )

    st.selectbox(
        "🧭 Navegação Rápida (Mobile / Desktop)",
        options=secoes,
        key="nav_top_select",
        on_change=_sync_nav,
        args=("nav_top_select",),
    )

    secao_atual = st.session_state["nav_secao"]
    st.markdown("---")

    if secao_atual == "📊 Dashboard & Chefe":
        render_dashboard(gamificacao, cloud=cloud)
    elif secao_atual == "🎓 Sala de Aula (116 Aulas)":
        render_sala_de_aula(gamificacao, cloud=cloud)
    elif secao_atual == "🗺️ Cronograma (Trilhas)":
        render_trilhas(gamificacao, cloud=cloud)
    elif secao_atual == "🎮 Arena & Revisão":
        sub_ar, sub_rev, sub_fc = st.tabs(
            ["🎮 Arena Vunesp (PDFs)", "🧠 Revisão Espaçada do Dia", "⚡ Flashcards PC-SP"]
        )
        with sub_ar:
            render_arena_gamificada(cloud=cloud)
        with sub_rev:
            render_revisao_espacada(cloud=cloud)
        with sub_fc:
            render_flashcards(cloud=cloud)
    elif secao_atual == "📝 Simulados & Discursiva":
        sub_sg, sub_ls, sub_pe = st.tabs(
            ["🏆 Simulado Geral (80q)", "⚖️ Simulado Lei Seca", "✍️ Prova Escrita (Discursiva)"]
        )
        with sub_sg:
            render_simulado_geral(cloud=cloud)
        with sub_ls:
            render_simulado_lei_seca(cloud=cloud)
        with sub_pe:
            render_prova_escrita(cloud=cloud)
    elif secao_atual == "⏱️ Foco (Timer)":
        render_foco(cloud=cloud)
    elif secao_atual == "📓 Questões & Erros":
        render_questoes(cloud=cloud)
    elif secao_atual == "📋 Edital PC-SP":
        render_edital(cloud=cloud)
    elif secao_atual == "🏆 Loja 3D & Conquistas":
        render_conquistas(gamificacao, cloud=cloud)

    st.divider()
    origem_dados = "na sua conta da nuvem (Supabase)" if cloud is not None else "no banco local (`estudos.db`)"
    with st.expander("⚙️ Gerenciar Dados (Zerar aplicativo)"):
        st.warning(
            "Atenção: esta ação apaga **permanentemente** todas as sessões, revisões, caderno de erros, "
            f"blocos de questões, falhas, moedas, itens da loja, XP e medalhas armazenados {origem_dados}."
        )
        confirmar_limpeza = st.checkbox(
            "Confirmo que desejo limpar todos os dados e recomeçar do zero",
            key="confirmar_limpeza_dados",
        )
        if st.button(
            "🗑️ Limpar todos os dados",
            type="primary",
            disabled=not confirmar_limpeza,
            key="btn_limpar_todos_dados",
        ):
            removidos = db.limpar_todos_dados(cloud=cloud)
            _resetar_timer(50, modo="estudo")
            st.session_state["timer_tipo"] = "Normal"
            st.session_state["mostrar_form_falha"] = False
            total_apagado = sum(removidos.values())
            st.session_state["aviso_limpeza"] = (
                f"Dados zerados! {total_apagado} registro(s) removido(s) e perfil reiniciado."
            )
            st.rerun()


if __name__ == "__main__":
    main()
