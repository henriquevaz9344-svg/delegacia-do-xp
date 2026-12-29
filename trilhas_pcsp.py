"""Carregamento e regras de prêmios das Trilhas Estratégicas PC-SP (Trilha 00 a Trilha 18)."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

TRILHAS_JSON_PATH = Path(__file__).resolve().parent / "trilhas_data.json"

XP_POR_TAREFA_TRILHA = 20
MOEDAS_POR_TAREFA_TRILHA = 5
XP_BONUS_TRILHA_COMPLETA = 150
MOEDAS_BONUS_TRILHA_COMPLETA = 50

# Prêmios progressivos de marco conforme o número de trilhas 100% concluídas
MARCOS_PREMIOS_TRILHAS: tuple[dict[str, Any], ...] = (
    {
        "id": "premio_t1",
        "meta_trilhas": 1,
        "icone": "🔰",
        "titulo": "Kit Recruta das Trilhas",
        "descricao": "Concluir 1 trilha completa (100%)",
        "xp_bonus": 150,
        "moedas_bonus": 50,
    },
    {
        "id": "premio_t3",
        "meta_trilhas": 3,
        "icone": "🥉",
        "titulo": "Insígnia Cabo de Operações",
        "descricao": "Concluir 3 trilhas completas",
        "xp_bonus": 300,
        "moedas_bonus": 100,
    },
    {
        "id": "premio_t6",
        "meta_trilhas": 6,
        "icone": "🥈",
        "titulo": "Selo Sargento Tático",
        "descricao": "Concluir 6 trilhas completas",
        "xp_bonus": 500,
        "moedas_bonus": 150,
    },
    {
        "id": "premio_t10",
        "meta_trilhas": 10,
        "icone": "🥇",
        "titulo": "Troféu Inspetor de Campo",
        "descricao": "Concluir 10 trilhas completas",
        "xp_bonus": 800,
        "moedas_bonus": 250,
    },
    {
        "id": "premio_t15",
        "meta_trilhas": 15,
        "icone": "🌟",
        "titulo": "Estrela Delegado em Formação",
        "descricao": "Concluir 15 trilhas completas",
        "xp_bonus": 1200,
        "moedas_bonus": 350,
    },
    {
        "id": "premio_t19",
        "meta_trilhas": 19,
        "icone": "👑",
        "titulo": "Distintivo Ouro PC-SP",
        "descricao": "Fechar todas as 19 trilhas (00 a 18)",
        "xp_bonus": 2000,
        "moedas_bonus": 500,
    },
)

MAPA_DISCIPLINA_PARA_MATERIA: dict[str, str] = {
    "Português": "Língua Portuguesa",
    "Língua Portuguesa": "Língua Portuguesa",
    "Direito Penal": "Direito Penal",
    "Direito Processual Penal": "Direito Processual Penal",
    "Legislação Especial": "Legislação Especial",
    "Legislação Penal Especial": "Legislação Especial",
    "Direito Constitucional": "Direito Constitucional",
    "Direito Administrativo": "Direito Administrativo",
    "Direitos Humanos": "Direitos Humanos",
    "Criminologia": "Criminologia",
    "Informática": "Informática",
    "RLM": "Raciocínio Lógico (RLM)",
    "Raciocínio Lógico": "Raciocínio Lógico (RLM)",
    "Atualidades": "Atualidades",
}

_CACHE_TRILHAS: list[dict[str, Any]] | None = None


def tarefa_uid(trilha_num: int, tarefa_num: int) -> str:
    return f"t{int(trilha_num):02d}_{int(tarefa_num):03d}"


def carregar_trilhas() -> list[dict[str, Any]]:
    """Carrega e indexa as 19 trilhas (Trilha 00 a Trilha 18) de trilhas_data.json."""
    global _CACHE_TRILHAS
    if _CACHE_TRILHAS is not None:
        return _CACHE_TRILHAS

    if not TRILHAS_JSON_PATH.exists():
        _CACHE_TRILHAS = []
        return _CACHE_TRILHAS

    raw = json.loads(TRILHAS_JSON_PATH.read_text(encoding="utf-8"))
    resultado: list[dict[str, Any]] = []
    for bloco in raw:
        num = int(bloco["numero"])
        tarefas_fmt: list[dict[str, Any]] = []
        for tar in bloco.get("tarefas", []):
            t_num = int(tar["tarefa"])
            disc = str(tar.get("disciplina", "")).strip()
            tarefas_fmt.append(
                {
                    "uid": tarefa_uid(num, t_num),
                    "tarefa": t_num,
                    "trilha": num,
                    "disciplina": disc,
                    "materia_app": MAPA_DISCIPLINA_PARA_MATERIA.get(disc, "Atualidades"),
                    "tipo": str(tar.get("tipo", "Teoria")).strip(),
                    "conteudo": str(tar.get("conteudo", "")).strip(),
                }
            )
        resultado.append(
            {
                "numero": num,
                "titulo": str(bloco.get("titulo", f"Trilha {num:02d}")),
                "tarefas": tarefas_fmt,
            }
        )
    _CACHE_TRILHAS = resultado
    return _CACHE_TRILHAS


def todos_uids_trilhas() -> set[str]:
    return {
        tar["uid"]
        for trilha in carregar_trilhas()
        for tar in trilha["tarefas"]
    }


def calcular_resumo_trilhas(concluidas_ids: list[str] | set[str]) -> dict[str, Any]:
    """Calcula progresso, trilhas finalizadas, prêmios desbloqueados e bônus de XP/moedas."""
    trilhas = carregar_trilhas()
    validos = todos_uids_trilhas()
    feitos = set(concluidas_ids) & validos

    trilhas_detalhe: list[dict[str, Any]] = []
    trilhas_completas_qtd = 0
    trilha_00_completa = False
    proxima_tarefa: dict[str, Any] | None = None

    for trilha in trilhas:
        tarefas = trilha["tarefas"]
        tot = len(tarefas)
        ok = sum(1 for tar in tarefas if tar["uid"] in feitos)
        completa = tot > 0 and ok == tot
        if completa:
            trilhas_completas_qtd += 1
            if trilha["numero"] == 0:
                trilha_00_completa = True

        tarefas_com_estado = []
        for tar in tarefas:
            done = tar["uid"] in feitos
            item = {**tar, "concluida": done}
            tarefas_com_estado.append(item)
            if not done and proxima_tarefa is None:
                proxima_tarefa = item

        trilhas_detalhe.append(
            {
                "numero": trilha["numero"],
                "titulo": trilha["titulo"],
                "concluidas": ok,
                "total": tot,
                "percentual": round((ok / tot) * 100.0, 1) if tot else 0.0,
                "completa": completa,
                "tarefas": tarefas_com_estado,
            }
        )

    premios: list[dict[str, Any]] = []
    xp_marcos = 0
    moedas_marcos = 0
    proximo_premio: dict[str, Any] | None = None
    for marco in MARCOS_PREMIOS_TRILHAS:
        desb = trilhas_completas_qtd >= marco["meta_trilhas"]
        if desb:
            xp_marcos += marco["xp_bonus"]
            moedas_marcos += marco["moedas_bonus"]
        elif proximo_premio is None:
            proximo_premio = {
                **marco,
                "faltam_trilhas": marco["meta_trilhas"] - trilhas_completas_qtd,
            }
        premios.append({**marco, "desbloqueado": desb})

    xp_tarefas = len(feitos) * XP_POR_TAREFA_TRILHA
    moedas_tarefas = len(feitos) * MOEDAS_POR_TAREFA_TRILHA
    xp_trilhas_fechadas = trilhas_completas_qtd * XP_BONUS_TRILHA_COMPLETA
    moedas_trilhas_fechadas = trilhas_completas_qtd * MOEDAS_BONUS_TRILHA_COMPLETA

    total_tarefas = len(validos)
    return {
        "total_trilhas": len(trilhas),
        "trilhas_completas_qtd": trilhas_completas_qtd,
        "trilha_00_completa": trilha_00_completa,
        "total_tarefas": total_tarefas,
        "tarefas_concluidas_qtd": len(feitos),
        "percentual_geral": round((len(feitos) / total_tarefas) * 100.0, 1) if total_tarefas else 0.0,
        "trilhas": trilhas_detalhe,
        "proxima_tarefa": proxima_tarefa,
        "premios": premios,
        "proximo_premio": proximo_premio,
        "xp_total_trilhas": xp_tarefas + xp_trilhas_fechadas + xp_marcos,
        "moedas_total_trilhas": moedas_tarefas + moedas_trilhas_fechadas + moedas_marcos,
    }
