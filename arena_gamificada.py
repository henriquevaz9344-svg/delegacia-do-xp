"""Arena Gamificada de Questões Vunesp extraídas dos PDFs de conteúdo da PC-SP."""

from __future__ import annotations

import json
from pathlib import Path
import random
from typing import Any

QUESTOES_CONTEUDO_PATH = Path(__file__).resolve().parent / "questoes_conteudo.json"

_CACHE_QUESTOES: list[dict[str, Any]] | None = None

MAPA_MATERIA_APP: dict[str, str] = {
    "Estatuto PC-SP / Lei 10.261": "Direito Administrativo",
}


def carregar_questoes_conteudo() -> list[dict[str, Any]]:
    """Carrega todas as questões Vunesp/Concurso extraídas da pasta conteudo."""
    global _CACHE_QUESTOES
    if _CACHE_QUESTOES is not None:
        return _CACHE_QUESTOES

    if not QUESTOES_CONTEUDO_PATH.exists():
        _CACHE_QUESTOES = []
        return _CACHE_QUESTOES

    raw = json.loads(QUESTOES_CONTEUDO_PATH.read_text(encoding="utf-8"))
    for q in raw:
        mat = str(q.get("materia", ""))
        q["materia_app"] = MAPA_MATERIA_APP.get(mat, mat)
    _CACHE_QUESTOES = raw
    return _CACHE_QUESTOES


def listar_materias_arena() -> list[str]:
    """Lista as matérias disponíveis no banco extraído dos PDFs."""
    presentes = {q["materia"] for q in carregar_questoes_conteudo()}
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


def sortear_desafio_arena(
    materia: str = "Todas (Desafio Misto Vunesp)",
    quantidade: int = 10,
    apenas_vunesp: bool = False,
    seed: int | None = None,
) -> list[dict[str, Any]]:
    """Sorteia uma rodada de questões para a Arena Gamificada."""
    pool = list(carregar_questoes_conteudo())
    if materia != "Todas (Desafio Misto Vunesp)":
        pool = [q for q in pool if q["materia"] == materia]
    if apenas_vunesp:
        v_pool = [q for q in pool if q.get("eh_vunesp")]
        if v_pool:
            pool = v_pool

    rng = random.Random(seed)
    rng.shuffle(pool)
    return pool[: max(1, min(quantidade, len(pool)))] if pool else []


def sortear_desafio_por_aula(
    arquivo_pdf: str,
    materia: str,
    quantidade: int = 10,
    seed: int | None = None,
) -> list[dict[str, Any]]:
    """Sorteia questões priorizando exatamente o PDF da aula selecionada na Sala de Aula."""
    pool = list(carregar_questoes_conteudo())
    do_arquivo = [q for q in pool if q.get("arquivo") == arquivo_pdf]
    rng = random.Random(seed)
    if do_arquivo:
        rng.shuffle(do_arquivo)
        if len(do_arquivo) >= quantidade:
            return do_arquivo[:quantidade]
        usados = {q["id"] for q in do_arquivo}
        complemento = [q for q in pool if q["materia"] == materia and q["id"] not in usados]
        rng.shuffle(complemento)
        return (do_arquivo + complemento)[:quantidade]
    return sortear_desafio_arena(materia=materia, quantidade=quantidade, seed=seed)


def calcular_multiplicador_combo(combo_atual: int) -> float:
    """Retorna multiplicador de XP baseado na sequência de acertos sem errar."""
    if combo_atual >= 5:
        return 3.0
    if combo_atual >= 3:
        return 2.0
    if combo_atual >= 2:
        return 1.5
    return 1.0


def xp_acerto_arena(combo_atual: int) -> int:
    """XP ganho ao acertar uma questão na Arena (base 10 XP * multiplicador)."""
    return int(round(10 * calcular_multiplicador_combo(combo_atual)))
