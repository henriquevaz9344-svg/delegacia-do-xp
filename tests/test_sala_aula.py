from datetime import date
import pytest

import database as db
import sala_de_aula as sala


def test_carregar_todas_as_116_aulas_da_sala_de_aula():
    aulas = sala.carregar_aulas()
    assert len(aulas) == 116
    materias = sala.listar_materias_sala()
    assert len(materias) == 11
    for a in aulas:
        assert a["titulo"].strip()
        assert len(a["topicos"]) >= 1
        assert len(a.get("conteudo", "").strip()) >= 80
        assert a["materia_app"] in db.MATERIAS_PCSP


def test_concluir_aula_sala_soma_xp_e_moedas(tmp_path):
    p = tmp_path / "sala.db"
    db.init_db(db_path=p)

    aulas = sala.carregar_aulas()
    primeira = aulas[0]["id"]
    segunda = aulas[1]["id"]

    db.alternar_aula_sala(primeira, True, db_path=p)
    db.alternar_aula_sala(segunda, True, db_path=p)

    resumo = db.obter_progresso_sala(db_path=p)
    assert resumo["concluidas_qtd"] == 2
    assert resumo["total_aulas"] == 116

    g = db.obter_gamificacao(hoje=date(2026, 12, 29), db_path=p)
    # 2 aulas * 15 XP = 30 XP; 30//5 (6) + 2*5 (10) = 16 moedas
    assert g["xp_total"] == 30
    assert g["moedas_saldo"] == 16

    # Desmarca 1 aula
    db.alternar_aula_sala(primeira, False, db_path=p)
    assert db.obter_progresso_sala(db_path=p)["concluidas_qtd"] == 1

    with pytest.raises(ValueError):
        db.alternar_aula_sala("aula_inexistente", True, db_path=p)
