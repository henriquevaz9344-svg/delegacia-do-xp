from datetime import date
import pytest

import database as db
from mascote import render_inspetor_caramelo_html, render_som_alerta_html


def test_editar_e_excluir_lancamentos_sqlite(tmp_path):
    p = tmp_path / "crud.db"
    db.init_db(db_path=p)

    sid = db.registrar_sessao("Direito Penal", 50, "Normal", True, data="2026-12-28", db_path=p)
    qid = db.registrar_questoes("Direito Penal", 20, 14, data="2026-12-28", db_path=p)
    fid = db.registrar_falha("Distração", "Celular", data="2026-12-28", db_path=p)

    assert db.atualizar_questoes(qid, "Informática", 25, 22, "2026-12-27", db_path=p) is True
    q_list = db.listar_questoes_recentes(limite=5, db_path=p)
    assert len(q_list) == 1
    assert q_list[0]["materia"] == "Informática"
    assert q_list[0]["acertos"] == 22

    assert db.excluir_sessao(sid, db_path=p) is True
    assert db.excluir_questoes(qid, db_path=p) is True
    assert db.excluir_falha(fid, db_path=p) is True
    assert db.listar_sessoes_recentes(db_path=p) == []
    assert db.listar_questoes_recentes(db_path=p) == []
    assert db.listar_falhas_recentes(db_path=p) == []


def test_revisoes_espacadas_24h_7d_30d_e_xp(tmp_path):
    p = tmp_path / "rev.db"
    db.init_db(db_path=p)

    ids = db.agendar_revisoes_sessao(
        "Direito Processual Penal",
        topico="Inquérito Policial",
        data_origem="2026-12-20",
        db_path=p,
    )
    assert len(ids) == 3

    hoje = date(2026-0, 12, 27) if False else date(2026, 12, 27)
    revs = db.listar_revisoes(hoje=hoje, apenas_pendentes=True, db_path=p)
    assert [r["etapa"] for r in revs] == ["24h", "7d", "30d"]
    assert [r["status"] for r in revs] == ["atrasada", "hoje", "futura"]

    # Conclui revisão atrasada (+25 XP e +15 moedas extras)
    assert db.concluir_revisao(ids[0], True, db_path=p) is True
    g = db.obter_gamificacao(hoje=hoje, db_path=p)
    assert g["revisoes_concluidas"] == 1
    assert g["revisoes_hoje_pendentes"] == 1
    assert g["xp_total"] == 25
    assert g["moedas_saldo"] == (25 // 5) + 15

    assert db.excluir_revisao(ids[2], db_path=p) is True
    assert len(db.listar_revisoes(hoje=hoje, apenas_pendentes=False, db_path=p)) == 2


def test_caderno_de_erros_crud_e_filtros(tmp_path):
    p = tmp_path / "erros.db"
    db.init_db(db_path=p)

    e1 = db.registrar_erro_estudo(
        "Direito Penal",
        "Confundi furto qualificado com roubo",
        correcao="Roubo exige violência ou grave ameaça",
        topico="Patrimônio",
        data="2026-12-28",
        db_path=p,
    )
    e2 = db.registrar_erro_estudo(
        "Informática",
        "Atalho Ctrl+H no navegador",
        correcao="Abre histórico",
        data="2026-12-28",
        db_path=p,
    )

    assert len(db.listar_erros_estudo(db_path=p)) == 2
    assert len(db.listar_erros_estudo(materia="Informática", db_path=p)) == 1

    db.marcar_erro_revisado(e1, True, db_path=p)
    abertos = db.listar_erros_estudo(apenas_nao_revisados=True, db_path=p)
    assert len(abertos) == 1 and abertos[0]["id"] == e2

    assert db.excluir_erro_estudo(e1, db_path=p) is True
    assert len(db.listar_erros_estudo(db_path=p)) == 1


def test_lojinha_3d_e_escudo_de_ofensiva_salva_streak(tmp_path):
    p = tmp_path / "loja.db"
    db.init_db(db_path=p)

    # Gera bastante XP/moedas estudando anteontem (26/12) e 25/12, mas pulando ontem (27/12)
    db.registrar_sessao("Direito Penal", 240, "Normal", True, data="2026-12-25", db_path=p)
    db.registrar_sessao("Informática", 240, "Normal", True, data="2026-12-26", db_path=p)
    db.registrar_questoes("Direito Penal", 50, 45, data="2026-12-26", db_path=p)

    hoje = date(2026, 12, 28)
    g0 = db.obter_gamificacao(hoje=hoje, db_path=p)
    assert g0["streak"] == 0  # pulou 27/12
    assert g0["moedas_saldo"] >= 200

    # Compra Óculos Táticos (80 moedas) -> já vem equipado
    perfil = db.comprar_item_loja("oculos_taticos", hoje=hoje, db_path=p)
    assert "oculos_taticos" in perfil["itens_comprados"]
    assert "oculos_taticos" in perfil["itens_equipados"]

    # Alterna desequipar e equipar
    eq = db.alternar_equipar_item("oculos_taticos", db_path=p)
    assert "oculos_taticos" not in eq
    eq2 = db.alternar_equipar_item("oculos_taticos", db_path=p)
    assert "oculos_taticos" in eq2

    # Compra Escudo de Ofensiva (120 moedas)
    perfil2 = db.comprar_item_loja("escudo_ofensiva", hoje=hoje, db_path=p)
    assert perfil2["escudos_ofensiva"] == 1

    # Hoje (28/12), pode salvar ontem (27/12)!
    g1 = db.obter_gamificacao(hoje=hoje, db_path=p)
    assert g1["pode_salvar_ontem"] is True

    db.usar_escudo_ofensiva(hoje=hoje, db_path=p)
    g2 = db.obter_gamificacao(hoje=hoje, db_path=p)
    assert g2["escudos_ofensiva"] == 0
    assert g2["pode_salvar_ontem"] is False
    # 25/12 + 26/12 + 27/12 (escudo) = 3 dias de ofensiva salvos!
    assert g2["streak"] == 3

    with pytest.raises(ValueError):
        db.usar_escudo_ofensiva(hoje=hoje, db_path=p)


def test_mascote_3d_com_acessorios_e_som_web_audio():
    html = render_inspetor_caramelo_html(
        humor="foco",
        acessorios=["oculos_taticos", "colete_pcsp", "caneca_cafe", "aura_dourada"],
    )
    assert 'data-items="aura_dourada,caneca_cafe,colete_pcsp,oculos_taticos"' in html
    assert "goldenAuraGroup" in html
    assert "steamPuffs" in html

    som = render_som_alerta_html("conclusao", nonce=7)
    assert "AudioContext" in som
    assert 'data-nonce="7"' in som
