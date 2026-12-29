"""Simulado Geral Oficial PC-SP (80 questões cronometradas no padrão Vunesp)."""

from __future__ import annotations

import random
from typing import Any

import arena_gamificada as arena
import banco_questoes as banco

DURACAO_PADRAO_MINUTOS = 240  # 4 horas padrão de prova objetiva PC-SP
NOTA_CORTE_PERC = 60.0

# Distribuição proporcional inspirada no edital PC-SP (80 questões)
DISTRIBUICAO_OFICIAL_80: tuple[tuple[str, tuple[str, ...], int], ...] = (
    ("Língua Portuguesa", ("Língua Portuguesa",), 16),
    (
        "Noções de Direito",
        (
            "Direito Penal",
            "Direito Processual Penal",
            "Legislação Especial",
            "Direito Constitucional",
            "Direito Administrativo",
            "Estatuto PC-SP / Lei 10.261",
            "Direitos Humanos",
        ),
        34,
    ),
    ("Criminologia", ("Criminologia",), 10),
    ("Informática", ("Informática",), 10),
    ("Raciocínio Lógico (RLM)", ("Raciocínio Lógico (RLM)",), 10),
)


def _normalizar_pool_completo() -> list[dict[str, Any]]:
    """Unifica questões dos PDFs (Arena) e de Lei Seca em formato único."""
    unificadas: list[dict[str, Any]] = []

    for q in arena.carregar_questoes_conteudo():
        unificadas.append(
            {
                "id": f"ar_{q['id']}",
                "materia": q["materia"],
                "materia_app": q.get("materia_app", q["materia"]),
                "banca": "VUNESP" if q.get("eh_vunesp") else q.get("banca", "Concurso"),
                "enunciado": q["enunciado"],
                "alternativas": dict(q["alternativas"]),
                "correta": q["correta"],
                "explicacao": q.get("comentario", ""),
            }
        )

    for q in banco.QUESTOES_LEI_SECA:
        unificadas.append(
            {
                "id": f"ls_{q['id']}",
                "materia": q["materia"],
                "materia_app": q["materia"],
                "banca": "VUNESP (Lei Seca)",
                "enunciado": q["enunciado"],
                "alternativas": dict(q["alternativas"]),
                "correta": q["correta"],
                "explicacao": f"{q['artigo_literal']} | Pegadinha: {q['pegadinha']}",
            }
        )

    return unificadas


def montar_simulado_geral(
    total_questoes: int = 80,
    seed: int | None = None,
) -> list[dict[str, Any]]:
    """Monta um simulado proporcional ao edital PC-SP (padrão 80 questões)."""
    rng = random.Random(seed)
    pool = _normalizar_pool_completo()
    if not pool:
        return []

    alvo = max(10, min(total_questoes, len(pool)))
    fator = alvo / 80.0
    usados: set[str] = set()
    selecionadas: list[dict[str, Any]] = []

    for nome_bloco, materias_bloco, cota_80 in DISTRIBUICAO_OFICIAL_80:
        cota = max(1, int(round(cota_80 * fator)))
        candidatos = [
            q for q in pool if q["materia"] in materias_bloco and q["id"] not in usados
        ]
        rng.shuffle(candidatos)
        escolhidas = candidatos[:cota]
        for q in escolhidas:
            usados.add(q["id"])
            selecionadas.append({**q, "bloco_edital": nome_bloco})

    if len(selecionadas) < alvo:
        restantes = [q for q in pool if q["id"] not in usados]
        rng.shuffle(restantes)
        for q in restantes[: alvo - len(selecionadas)]:
            usados.add(q["id"])
            selecionadas.append({**q, "bloco_edital": q["materia_app"]})

    return selecionadas[:alvo]


def avaliar_simulado_geral(
    questoes: list[dict[str, Any]],
    respostas: dict[str, str | None],
) -> dict[str, Any]:
    """Calcula nota final, acertos por bloco/matéria, status de corte e lista de erros."""
    total = len(questoes)
    acertos = 0
    por_bloco: dict[str, dict[str, int]] = {}
    por_materia_app: dict[str, list[int]] = {}
    erradas: list[dict[str, Any]] = []

    for q in questoes:
        qid = q["id"]
        bloco = q.get("bloco_edital", q["materia_app"])
        mat_app = q.get("materia_app", q["materia"])
        if bloco not in por_bloco:
            por_bloco[bloco] = {"total": 0, "acertos": 0}
        if mat_app not in por_materia_app:
            por_materia_app[mat_app] = [0, 0]

        por_bloco[bloco]["total"] += 1
        por_materia_app[mat_app][0] += 1

        marcada = respostas.get(qid)
        if marcada == q["correta"]:
            acertos += 1
            por_bloco[bloco]["acertos"] += 1
            por_materia_app[mat_app][1] += 1
        else:
            erradas.append({**q, "marcada": marcada or "Em branco"})

    perc = round((acertos / total) * 100.0, 1) if total else 0.0
    aprovado_corte = perc >= NOTA_CORTE_PERC
    xp_potencial = total * 2 + acertos * 3 + (100 if aprovado_corte else 0)

    blocos_resumo = []
    for bloco, dados in por_bloco.items():
        t_b = dados["total"]
        a_b = dados["acertos"]
        blocos_resumo.append(
            {
                "bloco": bloco,
                "total": t_b,
                "acertos": a_b,
                "percentual": round((a_b / t_b) * 100.0, 1) if t_b else 0.0,
            }
        )

    return {
        "total": total,
        "acertos": acertos,
        "percentual": perc,
        "aprovado_corte": aprovado_corte,
        "nota_corte": NOTA_CORTE_PERC,
        "xp_potencial": xp_potencial,
        "blocos": blocos_resumo,
        "por_materia_app": {k: tuple(v) for k, v in por_materia_app.items()},
        "erradas": erradas,
    }
