from datetime import date, timedelta
import sqlite3
import pytest

import database as db


@pytest.fixture
def tmp_db(tmp_path):
    path = tmp_path / "estudos_test.db"
    db.init_db(db_path=path)
    return path


def test_init_db_cria_tabelas_esperadas(tmp_db):
    with sqlite3.connect(tmp_db) as conn:
        tabelas = {
            row[0]
            for row in conn.execute(
                "SELECT name FROM sqlite_master WHERE type='table'"
            ).fetchall()
        }
    assert {"sessoes", "questoes", "motivos_falha"}.issubset(tabelas)


def test_registrar_sessao_e_minutos_do_dia(tmp_db):
    hoje = "2026-12-28"
    ontem = "2026-12-27"

    db.registrar_sessao("Direito Penal", 50, "Normal", True, data=hoje, db_path=tmp_db)
    db.registrar_sessao("Informática", 20, "Modo Resgate", True, data=hoje, db_path=tmp_db)
    # Sessão não concluída e sessão de outro dia NÃO entram no total de hoje
    db.registrar_sessao("Português", 50, "Normal", False, data=hoje, db_path=tmp_db)
    db.registrar_sessao("RLM", 50, "Normal", True, data=ontem, db_path=tmp_db)

    assert db.obter_minutos_dia(data=hoje, db_path=tmp_db) == 70


def test_registrar_sessao_valida_entradas(tmp_db):
    with pytest.raises(ValueError):
        db.registrar_sessao("Direito Penal", 0, "Normal", True, db_path=tmp_db)
    with pytest.raises(ValueError):
        db.registrar_sessao("Direito Penal", 50, "Invalido", True, db_path=tmp_db)


def test_streak_regra1_zero_dias_zerados(tmp_db):
    ref = date(2026, 12, 28)
    # Banco vazio -> streak 0
    assert db.calcular_streak(hoje=ref, db_path=tmp_db) == 0

    # Estudou ontem (Modo Resgate) e anteontem (Normal), ainda não estudou hoje -> mantém streak 2
    db.registrar_sessao(
        "Direito Penal", 50, "Normal", True,
        data=(ref - timedelta(days=2)).isoformat(), db_path=tmp_db,
    )
    db.registrar_sessao(
        "Informática", 20, "Modo Resgate", True,
        data=(ref - timedelta(days=1)).isoformat(), db_path=tmp_db,
    )
    assert db.calcular_streak(hoje=ref, db_path=tmp_db) == 2

    # Sessão NÃO concluída hoje não altera o streak
    db.registrar_sessao(
        "Português", 50, "Normal", False, data=ref.isoformat(), db_path=tmp_db
    )
    assert db.calcular_streak(hoje=ref, db_path=tmp_db) == 2

    # Concluiu Modo Resgate hoje -> streak sobe para 3
    db.registrar_sessao(
        "Português", 20, "Modo Resgate", True, data=ref.isoformat(), db_path=tmp_db
    )
    assert db.calcular_streak(hoje=ref, db_path=tmp_db) == 3


def test_streak_zera_apos_lacuna_de_dois_dias(tmp_db):
    ref = date(2026, 12, 28)
    db.registrar_sessao(
        "Direito Penal", 50, "Normal", True,
        data=(ref - timedelta(days=2)).isoformat(), db_path=tmp_db,
    )
    assert db.calcular_streak(hoje=ref, db_path=tmp_db) == 0


def test_resumo_semanal_retorna_7_dias_em_ordem(tmp_db):
    ref = date(2026, 12, 28)
    db.registrar_sessao("Direito Penal", 50, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_sessao("Direito Penal", 20, "Modo Resgate", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_sessao(
        "Informática", 50, "Normal", True,
        data=(ref - timedelta(days=3)).isoformat(), db_path=tmp_db,
    )

    resumo = db.obter_resumo_semanal(hoje=ref, db_path=tmp_db)
    assert len(resumo) == 7
    assert resumo[0]["data"] == (ref - timedelta(days=6)).isoformat()
    assert resumo[-1]["data"] == ref.isoformat()
    assert resumo[-1]["minutos"] == 70
    assert resumo[-4]["minutos"] == 50
    assert resumo[0]["minutos"] == 0


def test_questoes_validacao_e_taxa_acerto_por_materia(tmp_db):
    db.registrar_questoes("Direito Penal", 20, 16, data="2026-12-28", db_path=tmp_db)
    db.registrar_questoes("Direito Penal", 10, 8, data="2026-12-28", db_path=tmp_db)
    db.registrar_questoes("Informática", 20, 10, data="2026-12-28", db_path=tmp_db)

    desempenho = db.obter_desempenho_materias(db_path=tmp_db)
    por_materia = {d["materia"]: d for d in desempenho}

    assert por_materia["Direito Penal"]["total_feitas"] == 30
    assert por_materia["Direito Penal"]["acertos"] == 24
    assert por_materia["Direito Penal"]["taxa_acerto"] == pytest.approx(80.0)
    assert por_materia["Informática"]["taxa_acerto"] == pytest.approx(50.0)

    with pytest.raises(ValueError):
        db.registrar_questoes("RLM", 10, 11, db_path=tmp_db)
    with pytest.raises(ValueError):
        db.registrar_questoes("RLM", 0, 0, db_path=tmp_db)
    with pytest.raises(ValueError):
        db.registrar_questoes("RLM", 10, -1, db_path=tmp_db)


def test_registrar_e_listar_motivos_falha(tmp_db):
    db.registrar_falha("Procrastinação", "Fiquei no celular", data="2026-12-28", db_path=tmp_db)
    falhas = db.listar_falhas_recentes(db_path=tmp_db)
    assert len(falhas) == 1
    assert falhas[0]["motivo"] == "Procrastinação"
    assert falhas[0]["observacao"] == "Fiquei no celular"

    with pytest.raises(ValueError):
        db.registrar_falha("Motivo Inexistente", "", db_path=tmp_db)


def test_recomendacoes_foco_prioriza_pior_acerto_e_negligencia(tmp_db):
    ref = date(2026, 12, 28)

    # Direito Penal: estudou hoje (100 min) e 90% de acerto -> baixa prioridade (Manutenção)
    db.registrar_sessao("Direito Penal", 50, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_sessao("Direito Penal", 50, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_questoes("Direito Penal", 20, 18, data=ref.isoformat(), db_path=tmp_db)

    # Informática: 0 min nos últimos 7 dias e 40% de acerto (peso alto PC-SP) -> prioridade máxima!
    db.registrar_questoes("Informática", 20, 8, data=ref.isoformat(), db_path=tmp_db)

    # Língua Portuguesa: estudou hoje (50 min), mas acerto mediano (70%) -> prioridade intermediária
    db.registrar_sessao("Língua Portuguesa", 50, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_questoes("Língua Portuguesa", 20, 14, data=ref.isoformat(), db_path=tmp_db)

    recs = db.obter_recomendacoes_foco(hoje=ref, db_path=tmp_db)
    assert len(recs) == len(db.MATERIAS_PCSP)

    mapa = {r["materia"]: r for r in recs}
    # Informática (acerto 40% + 0 min) deve ter score maior que Português (70%) e Direito Penal (90%)
    assert mapa["Informática"]["score_prioridade"] > mapa["Língua Portuguesa"]["score_prioridade"]
    assert mapa["Língua Portuguesa"]["score_prioridade"] > mapa["Direito Penal"]["score_prioridade"]
    assert recs[0]["materia"] == "Informática"
    assert "Foco Máximo" in mapa["Informática"]["nivel"]
    assert "Manutenção" in mapa["Direito Penal"]["nivel"]
    assert mapa["Informática"]["motivo_recomendacao"]


def test_gamificacao_xp_patente_medalhas_e_missoes(tmp_db):
    ref = date(2026, 12, 28)

    # Banco vazio: nível 1 (Candidato), 0 XP, 0 medalhas, humor alerta
    g0 = db.obter_gamificacao(hoje=ref, db_path=tmp_db)
    assert g0["xp_total"] == 0
    assert g0["nivel"] == 1
    assert g0["patente"] == "Candidato"
    assert g0["humor_mascote"] == "alerta"
    assert g0["medalhas_desbloqueadas"] == 0

    # Adiciona 3 dias seguidos (incluindo hoje com 240 min + Modo Resgate + 20 questões 85% + 1 falha)
    db.registrar_sessao("Direito Penal", 50, "Normal", True, data=(ref - timedelta(days=2)).isoformat(), db_path=tmp_db)
    db.registrar_sessao("Informática", 20, "Modo Resgate", True, data=(ref - timedelta(days=1)).isoformat(), db_path=tmp_db)
    for _ in range(4):
        db.registrar_sessao("Direito Penal", 50, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_sessao("Português", 40, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_questoes("Direito Penal", 20, 17, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_falha("Distração", "Celular", data=ref.isoformat(), db_path=tmp_db)

    g1 = db.obter_gamificacao(hoje=ref, db_path=tmp_db)
    # Sessões Normal: (50 + 200 + 40) * 2 = 580 XP; Resgate: 20 * 1.5 = 30 XP
    # Questões: 20*2 + 17*3 = 91 XP; Streak 3 dias: 3*25 = 75 XP -> Total = 776 XP (Nível 3: Agente de Campo)
    assert g1["xp_total"] == 776
    assert g1["nivel"] == 3
    assert g1["patente"] == "Agente de Campo"
    assert g1["humor_mascote"] == "feliz"
    assert g1["progresso_nivel"] > 0.0

    conquistas = {m["id"]: m["desbloqueada"] for m in g1["medalhas"]}
    assert conquistas["primeiro_passo"] is True
    assert conquistas["resgate"] is True
    assert conquistas["streak_3"] is True
    assert conquistas["meta_240"] is True
    assert conquistas["sniper_80"] is True
    assert conquistas["autoconhecimento"] is True
    assert conquistas["centuriao"] is False

    missoes = {m["id"]: m["concluida"] for m in g1["missoes_diarias"]}
    assert missoes["sessao_hoje"] is True
    assert missoes["questoes_hoje"] is True
    assert missoes["meta_hoje"] is True


def test_limpar_todos_dados_zera_tabelas_e_metricas(tmp_db):
    ref = date(2026, 12, 28)
    db.registrar_sessao("Direito Penal", 50, "Normal", True, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_questoes("Informática", 20, 15, data=ref.isoformat(), db_path=tmp_db)
    db.registrar_falha("Cansaço", "Teste", data=ref.isoformat(), db_path=tmp_db)

    removidos = db.limpar_todos_dados(db_path=tmp_db)
    assert removidos == {
        "sessoes": 1,
        "questoes": 1,
        "motivos_falha": 1,
        "revisoes": 0,
        "caderno_erros": 0,
        "fila_revisao_questoes": 0,
        "anotacoes_aulas": 0,
    }

    assert db.obter_minutos_dia(data=ref.isoformat(), db_path=tmp_db) == 0
    assert db.calcular_streak(hoje=ref, db_path=tmp_db) == 0
    assert db.obter_desempenho_materias(db_path=tmp_db) == []
    assert db.listar_falhas_recentes(db_path=tmp_db) == []
    assert db.obter_gamificacao(hoje=ref, db_path=tmp_db)["xp_total"] == 0



