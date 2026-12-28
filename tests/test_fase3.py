from datetime import date
import pytest

import banco_questoes as bq
import database as db
import supabase_client as sb


def test_metas_flexiveis_e_contagem_regressiva(tmp_path):
    p = tmp_path / "metas.db"
    db.init_db(db_path=p)

    # 2026-12-28 é segunda-feira; 2026-12-27 é domingo
    segunda = date(2026, 12, 28)
    domingo = date(2026, 12, 27)

    db.salvar_config_metas(
        meta_semana_min=120,
        meta_fim_semana_min=300,
        data_prova="2027-01-27",
        db_path=p,
    )

    db.registrar_sessao("Direito Penal", 120, "Normal", True, data="2026-12-28", db_path=p)
    g_seg = db.obter_gamificacao(hoje=segunda, db_path=p)
    assert g_seg["meta_hoje"] == 120
    assert g_seg["meta_semana_min"] == 120
    assert g_seg["meta_fim_semana_min"] == 300
    assert g_seg["dias_para_prova"] == 30
    assert g_seg["humor_mascote"] == "feliz"  # bateu a meta flexível de 120 min na segunda!

    g_dom = db.obter_gamificacao(hoje=domingo, db_path=p)
    assert g_dom["meta_hoje"] == 300

    with pytest.raises(ValueError):
        db.salvar_config_metas(10, 240, db_path=p)


def test_exportar_caderno_erros_csv_e_markdown():
    erros = [
        {
            "id": 1,
            "data": "2026-12-28",
            "materia": "Direito Penal",
            "topico": "Art. 4º CP",
            "erro_pegadinha": "Troquei Tempo por Lugar do crime",
            "correcao": "LUTA: Lugar = Ubiquidade, Tempo = Atividade",
            "revisado": False,
        }
    ]
    csv_txt = db.exportar_caderno_erros_csv(erros)
    assert "Data;Matéria;Tópico/Artigo" in csv_txt
    assert "Troquei Tempo por Lugar do crime" in csv_txt

    md_txt = db.exportar_caderno_erros_markdown(erros)
    assert "# 📓 Caderno de Erros PC-SP" in md_txt
    assert "Art. 4º CP" in md_txt
    assert "LUTA" in md_txt


def test_recover_password_chama_endpoint_auth(monkeypatch):
    chamadas = []

    def fake_http(method, full_url, headers, body=None, timeout=15):
        chamadas.append((method, full_url, body))
        return 200, {}

    monkeypatch.setattr(sb, "_http_json", fake_http)
    sb.recover_password("https://exemplo.supabase.co", "sb_publishable_fake", "USER@Exemplo.com")
    assert len(chamadas) == 1
    assert chamadas[0][1].endswith("/auth/v1/recover")
    assert chamadas[0][2] == {"email": "user@exemplo.com"}

    with pytest.raises(sb.SupabaseError):
        sb.recover_password("https://exemplo.supabase.co", "sb_publishable_fake", "email-invalido")


def test_banco_expandido_inclui_portugues_informatica_rlm_e_lei_seca():
    assert len(bq.QUESTOES_LEI_SECA) == 100
    materias = set(bq.listar_materias_com_questoes())
    for esperada in (
        "Língua Portuguesa",
        "Informática",
        "Raciocínio Lógico (RLM)",
        "Direito Penal",
        "Direito Processual Penal",
        "Legislação Especial",
        "Direito Constitucional",
        "Direito Administrativo",
        "Direitos Humanos",
    ):
        assert esperada in materias
