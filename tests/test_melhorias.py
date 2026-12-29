"""Testes das melhorias: Revisão Espaçada, Anotações, Simulado Geral 80q, Prova Escrita e Arena por Aula."""

from datetime import date, timedelta
from pathlib import Path

import arena_gamificada as arena
import database as db
import flashcards_pcsp as fc
import prova_escrita as pe
import simulado_geral as sg


def test_revisao_espacada_ciclo_completo(tmp_path: Path) -> None:
    db_file = tmp_path / "test_rev.db"
    db.init_db(db_file)
    hoje = date(2026, 12, 29)

    db.enfileirar_questao_revisao(
        qid="ar_teste_1",
        fonte="arena",
        materia="Direito Penal",
        enunciado="Qual a teoria do tempo do crime?",
        alternativas={"A": "Atividade", "B": "Resultado", "C": "Ubiquidade", "D": "Mista", "E": "Nenhuma"},
        correta="A",
        explicacao="Art. 4º do CP.",
        ref_date=hoje,
        db_path=db_file,
    )

    # Deve ficar pendente para amanhã (1 dia)
    assert db.listar_revisoes_questoes(apenas_pendentes=True, ref_date=hoje, db_path=db_file) == []
    d1 = hoje + timedelta(days=1)
    pend = db.listar_revisoes_questoes(apenas_pendentes=True, ref_date=d1, db_path=db_file)
    assert len(pend) == 1
    rev_id = pend[0]["id"]

    # Acertou -> vai para 7 dias
    r1 = db.registrar_resposta_revisao(rev_id, acertou=True, ref_date=d1, db_path=db_file)
    assert r1["etapa_dias"] == 7
    assert r1["acertos_seguidos"] == 1

    # Acertou em d1+7 -> vai para 15 dias
    d8 = d1 + timedelta(days=7)
    r2 = db.registrar_resposta_revisao(rev_id, acertou=True, ref_date=d8, db_path=db_file)
    assert r2["etapa_dias"] == 15

    # Errou -> reinicia para 1 dia
    d23 = d8 + timedelta(days=15)
    r3 = db.registrar_resposta_revisao(rev_id, acertou=False, ref_date=d23, db_path=db_file)
    assert r3["etapa_dias"] == 1
    assert r3["acertos_seguidos"] == 0


def test_anotacoes_aulas_e_limpeza(tmp_path: Path) -> None:
    db_file = tmp_path / "test_notas.db"
    db.init_db(db_file)

    db.salvar_anotacao_aula("aula_01", "Lembrar do art. 17 do CPP!", db_path=db_file)
    notas = db.obter_anotacoes_aulas(db_path=db_file)
    assert notas.get("aula_01") == "Lembrar do art. 17 do CPP!"

    db.limpar_todos_dados(db_path=db_file)
    assert db.obter_anotacoes_aulas(db_path=db_file) == {}


def test_simulado_geral_80_questoes() -> None:
    qs = sg.montar_simulado_geral(total_questoes=80, seed=42)
    assert len(qs) == 80
    respostas = {q["id"]: q["correta"] for q in qs[:50]}
    av = sg.avaliar_simulado_geral(qs, respostas)
    assert av["total"] == 80
    assert av["acertos"] == 50
    assert av["percentual"] == 62.5
    assert av["aprovado_corte"] is True
    assert len(av["erradas"]) == 30


def test_prova_escrita_vunesp() -> None:
    lista = pe.listar_discursivas()
    assert len(lista) >= 6
    q0 = lista[0]
    res_full = pe.calcular_nota_discursiva(q0, [True] * len(q0["criterios"]))
    assert res_full["nota"] == 100
    assert res_full["aprovado"] is True


def test_arena_sortear_por_aula() -> None:
    qs = arena.sortear_desafio_por_aula(arquivo_pdf="inexistente.pdf", materia="Direito Penal", quantidade=5, seed=1)
    assert len(qs) == 5
    assert all(q["materia"] == "Direito Penal" for q in qs)


def test_flashcards_ciclo_semanal_termometro_e_keywords(tmp_path: Path) -> None:
    db_file = tmp_path / "test_novos.db"
    db.init_db(db_file)
    db.registrar_questoes("Direito Penal", 10, 8, db_path=db_file)

    cards = fc.sortear_flashcards("Todas", seed=1)
    assert len(cards) >= 20

    ciclo = db.gerar_ciclo_semanal(db_path=db_file)
    assert len(ciclo) == 7
    assert all(c["min_teoria"] + c["min_questoes"] + c["min_revisao"] >= c["meta_min"] for c in ciclo)

    term = db.calcular_termometro_aprovacao(db_path=db_file)
    assert term["taxa_acerto"] == 80.0
    assert 0.0 <= term["indice"] <= 100.0

    q_disc = pe.listar_discursivas()[0]
    kw = pe.analisar_palavras_chave_resposta(q_disc, q_disc["espelho_correcao"])
    assert kw["percentual_termos"] >= 50.0
