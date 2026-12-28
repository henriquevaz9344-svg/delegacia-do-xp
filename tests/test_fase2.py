from datetime import date
import pytest

import database as db
import supabase_client as sb


def test_edital_verticalizado_progresso_e_xp(tmp_path):
    p = tmp_path / "edital.db"
    db.init_db(db_path=p)

    prog0 = db.obter_progresso_edital(db_path=p)
    assert prog0["concluidos_qtd"] == 0
    assert prog0["total_topicos"] >= 50
    assert len(prog0["por_materia"]) == len(db.MATERIAS_PCSP)

    db.alternar_topico_edital("dp_fato_tipico", True, db_path=p)
    db.alternar_topico_edital("dpp_inquerito", True, db_path=p)

    prog1 = db.obter_progresso_edital(db_path=p)
    assert prog1["concluidos_qtd"] == 2
    assert prog1["percentual"] > 0

    g = db.obter_gamificacao(hoje=date(2026, 12, 28), db_path=p)
    assert g["xp_total"] == 20  # +10 XP por tópico concluído

    # Desmarca 1 tópico
    db.alternar_topico_edital("dp_fato_tipico", False, db_path=p)
    assert db.obter_progresso_edital(db_path=p)["concluidos_qtd"] == 1

    with pytest.raises(ValueError):
        db.alternar_topico_edital("topico_inexistente", True, db_path=p)


def test_chefe_semanal_dano_derrota_e_recompensas(tmp_path):
    p = tmp_path / "boss.db"
    db.init_db(db_path=p)
    # 2026-12-28 é segunda-feira
    segunda = date(2026, 12, 28)

    db.registrar_sessao("Direito Penal", 500, "Normal", True, data="2026-12-28", db_path=p)
    db.registrar_questoes("Direito Penal", 150, 120, data="2026-12-28", db_path=p)
    revs = db.agendar_revisoes_sessao("Direito Penal", "Crimes", data_origem="2026-12-27", db_path=p)
    db.concluir_revisao(revs[0], True, db_path=p)  # data_revisao = 2026-12-28 (+40 HP)

    chefe = db.obter_chefe_semanal(hoje=segunda, db_path=p)
    # 500 (estudo) + (150*2 + 120 = 420 questoes) + 40 (revisao) = 960 HP
    assert chefe["dano_total"] == 960
    assert chefe["hp_restante"] == 40
    assert chefe["derrotado"] is False

    # Mais 50 min derruba o Chefão!
    db.registrar_sessao("Informática", 50, "Normal", True, data="2026-12-28", db_path=p)
    g = db.obter_gamificacao(hoje=segunda, db_path=p)
    assert g["chefe_semanal"]["derrotado"] is True
    assert g["chefes_derrotados"] == 1
    medalhas_map = {m["id"]: m["desbloqueada"] for m in g["medalhas"]}
    assert medalhas_map["caca_chefe"] is True


def test_mapa_de_calor_12_semanas_com_meta_e_escudo(tmp_path):
    p = tmp_path / "calor.db"
    db.init_db(db_path=p)
    hoje = date(2026, 12, 28)

    db.registrar_sessao("Direito Penal", 240, "Normal", True, data="2026-12-26", db_path=p)
    db.registrar_sessao("Informática", 50, "Normal", True, data="2026-12-28", db_path=p)
    # Compra e usa escudo para ontem (27/12)
    db.registrar_questoes("Direito Penal", 100, 90, data="2026-12-26", db_path=p)
    db.comprar_item_loja("escudo_ofensiva", hoje=hoje, db_path=p)
    db.usar_escudo_ofensiva(data_proteger="2026-12-27", hoje=hoje, db_path=p)

    calor = db.obter_mapa_calor(hoje=hoje, semanas=12, db_path=p)
    assert len(calor["z"]) == 7
    assert len(calor["z"][0]) == 12
    assert calor["dias_estudados"] == 2
    assert calor["dias_meta_batida"] == 1
    assert calor["dias_escudo"] == 1


def test_modo_turbo_cache_supabase_e_invalidacao(monkeypatch):
    chamadas = {"count": 0}

    def fake_http(method, full_url, headers, body=None, timeout=15):
        chamadas["count"] += 1
        if method == "GET":
            return 200, [{"id": 1, "valor": chamadas["count"]}]
        return 201, [{"id": 2}]

    monkeypatch.setattr(sb, "_http_json", fake_http)
    session = {
        "url": "https://exemplo.supabase.co",
        "api_key": "sb_publishable_fake",
        "access_token": "jwt_fake",
        "refresh_token": "ref_fake",
    }

    r1 = sb.rest_request(session, "GET", "sessoes", params=[("select", "id")])
    r2 = sb.rest_request(session, "GET", "sessoes", params=[("select", "id")])
    assert chamadas["count"] == 1  # segunda leitura veio do cache!
    assert r1 == r2

    # Escrita invalida o cache automaticamente
    sb.rest_request(session, "POST", "sessoes", body={"data": "2026-12-28"})
    r3 = sb.rest_request(session, "GET", "sessoes", params=[("select", "id")])
    assert chamadas["count"] == 3
    assert r3[0]["valor"] == 3
