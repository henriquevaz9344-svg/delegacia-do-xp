"""Módulo da Sala de Aula Gamificada — 116 aulas estruturadas por matéria para PC-SP."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

SALA_AULA_JSON_PATH = Path(__file__).resolve().parent / "sala_de_aula_data.json"

XP_POR_AULA = 15
MOEDAS_POR_AULA = 5

_CACHE_AULAS: list[dict[str, Any]] | None = None

DICAS_POR_MATERIA: dict[str, str] = {
    "Língua Portuguesa": "Na Vunesp, 60%+ da prova envolve interpretação, concordância, crase e pontuação. Leia o texto buscando a ideia central e resolva questões comentadas logo após a teoria.",
    "Direito Penal": "Foque na literalidade do Código Penal (Parte Geral arts. 1º a 120 e Crimes contra Pessoa, Patrimônio, Fé e Administração Pública). Atenção às causas de aumento e qualificadoras.",
    "Direito Processual Penal": "Memorize os prazos do Inquérito Policial, regras de flagrante, prisão preventiva/temporária, cadeia de custódia e provas — temas certos para Investigador e Escrivão.",
    "Legislação Especial": "Leia a lei seca com atenção aos prazos, penas (detenção vs. reclusão) e vedações expressas (ex.: Lei de Drogas, Maria da Penha, Abuso de Autoridade, Hediondos e Desarmamento).",
    "Direito Constitucional": "A Vunesp cobra letra fria da CF/88: art. 5º (incisos e remédios), art. 37 (Administração Pública) e art. 144 (Segurança Pública e Polícia Civil).",
    "Direito Administrativo": "Domine os princípios (LIMPE), poderes (especialmente Poder de Polícia), atributos do ato administrativo (PATI), responsabilidade civil e a reforma da Improbidade (Lei 14.230/21).",
    "Estatuto PC-SP / Lei 10.261": "Foco total nos deveres, proibições (art. 243), penalidades disciplinares (repreensão, suspensão, demissão simples vs. a bem do serviço público) e prazos prescricionais.",
    "Criminologia": "Diferencie objetos (crime, criminoso, vítima, controle social), escolas sociológicas (consenso vs. conflito), vitimização (1ª, 2ª e 3ª) e prevenção (primária, secundária e terciária).",
    "Direitos Humanos": "Atenção às garantias judiciais do Pacto de San José, DUDH/1948, Regras de Mandela e uso progressivo da força na atuação policial.",
    "Informática": "Pratique atalhos em português (Word/Excel/Chrome), fórmulas SE/SOMASE/CONT.SE, referência absoluta ($), protocolos de e-mail (SMTP/IMAP/POP3) e tipos de malware/backup.",
    "Raciocínio Lógico (RLM)": "Treine negação e equivalência da condicional (MANÉ e contrapositiva), Leis de De Morgan, negação de quantificadores (Todo/Algum) e tabelas de associação lógica.",
}


def carregar_aulas() -> list[dict[str, Any]]:
    """Carrega todas as aulas extraídas da pasta conteudo."""
    global _CACHE_AULAS
    if _CACHE_AULAS is not None:
        return _CACHE_AULAS

    if not SALA_AULA_JSON_PATH.exists():
        _CACHE_AULAS = []
        return _CACHE_AULAS

    _CACHE_AULAS = json.loads(SALA_AULA_JSON_PATH.read_text(encoding="utf-8"))
    return _CACHE_AULAS


def todas_ids_aulas() -> set[str]:
    return {a["id"] for a in carregar_aulas()}


def listar_materias_sala() -> list[str]:
    """Retorna as matérias da Sala de Aula na ordem estratégica do edital PC-SP."""
    presentes = {a["materia"] for a in carregar_aulas()}
    ordem = [
        "Língua Portuguesa",
        "Direito Penal",
        "Direito Processual Penal",
        "Legislação Especial",
        "Direito Constitucional",
        "Direito Administrativo",
        "Estatuto PC-SP / Lei 10.261",
        "Criminologia",
        "Direitos Humanos",
        "Informática",
        "Raciocínio Lógico (RLM)",
    ]
    return [m for m in ordem if m in presentes] + sorted(presentes - set(ordem))


def calcular_resumo_sala(concluidas_ids: list[str] | set[str]) -> dict[str, Any]:
    """Calcula progresso geral e por matéria na Sala de Aula."""
    aulas = carregar_aulas()
    validos = {a["id"] for a in aulas}
    feitos = set(concluidas_ids) & validos

    por_materia: dict[str, dict[str, Any]] = {}
    for mat in listar_materias_sala():
        por_materia[mat] = {
            "materia": mat,
            "concluidas": 0,
            "total": 0,
            "percentual": 0.0,
            "dica": DICAS_POR_MATERIA.get(mat, "Estude os tópicos centrais e resolva questões Vunesp."),
            "aulas": [],
        }

    for a in aulas:
        mat = a["materia"]
        done = a["id"] in feitos
        bloco = por_materia[mat]
        bloco["total"] += 1
        if done:
            bloco["concluidas"] += 1
        bloco["aulas"].append({**a, "concluida": done})

    for bloco in por_materia.values():
        tot = bloco["total"]
        bloco["percentual"] = round((bloco["concluidas"] / tot) * 100.0, 1) if tot else 0.0

    total_aulas = len(aulas)
    concluidas_qtd = len(feitos)
    return {
        "total_aulas": total_aulas,
        "concluidas_qtd": concluidas_qtd,
        "percentual_geral": round((concluidas_qtd / total_aulas) * 100.0, 1) if total_aulas else 0.0,
        "por_materia": list(por_materia.values()),
        "xp_total_aulas": concluidas_qtd * XP_POR_AULA,
        "moedas_total_aulas": concluidas_qtd * MOEDAS_POR_AULA,
    }
