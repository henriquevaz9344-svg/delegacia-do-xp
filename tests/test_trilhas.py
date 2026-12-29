from datetime import date
import pytest

import database as db
import trilhas_pcsp as tr


def test_carregar_todas_as_19_trilhas_e_309_tarefas():
    trilhas = tr.carregar_trilhas()
    assert len(trilhas) == 19
    assert [t["numero"] for t in trilhas] == list(range(19))
    total = sum(len(t["tarefas"]) for t in trilhas)
    assert total == 309
    for t in trilhas:
        assert len(t["tarefas"]) > 0
        for tar in t["tarefas"]:
            assert tar["materia_app"] in db.MATERIAS_PCSP
            assert tar["conteudo"]


def test_concluir_trilha_00_concede_xp_moedas_premio_e_medalha(tmp_path):
    p = tmp_path / "trilhas.db"
    db.init_db(db_path=p)

    trilha0 = tr.carregar_trilhas()[0]
    assert trilha0["numero"] == 0
    assert len(trilha0["tarefas"]) == 10

    for tar in trilha0["tarefas"][:-1]:
        res = db.alternar_tarefa_trilha(tar["uid"], True, db_path=p)
        assert res["concluida"] is True
        assert res["fechou_nova_trilha"] is False

    # Última tarefa fecha 100% da Trilha 00 e desbloqueia prêmio #1!
    ultima = trilha0["tarefas"][-1]
    res_fim = db.alternar_tarefa_trilha(ultima["uid"], True, db_path=p)
    assert res_fim["fechou_nova_trilha"] is True
    assert res_fim["trilhas_completas_qtd"] == 1

    g = db.obter_gamificacao(hoje=date(2026, 12, 29), db_path=p)
    # 10 tarefas * 20 XP (200) + 1 trilha fechada (150) + Premio Kit Recruta (150) = 500 XP
    assert g["xp_total"] == 500
    # 500//5 (100) + 10*5 (50) + 50 (trilha) + 50 (premio) = 250 moedas
    assert g["moedas_saldo"] == 250

    medalhas_map = {m["id"]: m["desbloqueada"] for m in g["medalhas"]}
    assert medalhas_map["trilha_00"] is True
    assert medalhas_map["trilhas_5"] is False

    with pytest.raises(ValueError):
        db.alternar_tarefa_trilha("t99_999", True, db_path=p)
