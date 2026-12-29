from streamlit.testing.v1 import AppTest
import database as db
from mascote import render_inspetor_caramelo_html


def test_mascote_html_contem_webgl_3d_e_animacoes():
    for humor in ("feliz", "foco", "alerta"):
        html = render_inspetor_caramelo_html(humor=humor)
        assert "<!DOCTYPE html>" in html
        assert "three.min.js" in html
        assert "WebGLRenderer" in html
        assert f'data-mood="{humor}"' in html


def test_app_renderiza_sem_erros_com_banco_vazio(tmp_path, monkeypatch):
    monkeypatch.setenv("DELEGACIA_FORCE_LOCAL", "1")
    tmp_db = tmp_path / "smoke_empty.db"
    monkeypatch.setattr(db, "DB_PATH", tmp_db)
    db.init_db(db_path=tmp_db)

    at = AppTest.from_file("../app.py", default_timeout=15)
    at.run()
    assert not at.exception
    assert len(at.sidebar.radio(key="nav_sidebar_radio").options) == 9

    # Testa troca de tela pelo seletor rápido e pelo menu lateral
    at.selectbox(key="nav_top_select").select("🎓 Sala de Aula (116 Aulas)").run()
    assert not at.exception
    assert at.session_state["nav_secao"] == "🎓 Sala de Aula (116 Aulas)"

    at.sidebar.radio(key="nav_sidebar_radio").set_value("📝 Simulados & Discursiva").run()
    assert not at.exception
    assert at.session_state["nav_secao"] == "📝 Simulados & Discursiva"

    # Testa fluxo completo de limpeza via checkbox + botão na UI
    at.checkbox(key="confirmar_limpeza_dados").check().run()
    assert not at.exception
    at.button(key="btn_limpar_todos_dados").click().run()
    assert not at.exception
    assert db.obter_gamificacao(db_path=tmp_db)["xp_total"] == 0


def test_app_renderiza_sem_erros_com_dados(tmp_path, monkeypatch):
    monkeypatch.setenv("DELEGACIA_FORCE_LOCAL", "1")
    tmp_db = tmp_path / "smoke_data.db"
    monkeypatch.setattr(db, "DB_PATH", tmp_db)
    db.init_db(db_path=tmp_db)
    db.registrar_sessao("Direito Penal", 240, "Normal", True, db_path=tmp_db)
    db.registrar_questoes("Direito Penal", 20, 17, db_path=tmp_db)
    db.registrar_falha("Cansaço", "Turno longo", db_path=tmp_db)
    db.agendar_revisoes_sessao("Direito Penal", "Crimes contra a vida", db_path=tmp_db)
    db.registrar_erro_estudo("Direito Penal", "Pegadinha Vunesp", "Regra certa", db_path=tmp_db)
    db.comprar_item_loja("oculos_taticos", db_path=tmp_db)
    db.alternar_topico_edital("dp_fato_tipico", True, db_path=tmp_db)

    at = AppTest.from_file("../app.py", default_timeout=15)
    at.run()
    assert not at.exception
    assert len(at.sidebar.radio(key="nav_sidebar_radio").options) == 9

    # Testa troca de tela pelo seletor rápido e pelo menu lateral
    at.selectbox(key="nav_top_select").select("🎓 Sala de Aula (116 Aulas)").run()
    assert not at.exception
    assert at.session_state["nav_secao"] == "🎓 Sala de Aula (116 Aulas)"

    at.sidebar.radio(key="nav_sidebar_radio").set_value("📝 Simulados & Discursiva").run()
    assert not at.exception
    assert at.session_state["nav_secao"] == "📝 Simulados & Discursiva"

    # Testa fluxo completo de limpeza via checkbox + botão na UI
    at.checkbox(key="confirmar_limpeza_dados").check().run()
    assert not at.exception
    at.button(key="btn_limpar_todos_dados").click().run()
    assert not at.exception
    assert db.obter_gamificacao(db_path=tmp_db)["xp_total"] == 0


def test_app_exibe_tela_login_quando_nuvem_ativa(monkeypatch):
    monkeypatch.delenv("DELEGACIA_FORCE_LOCAL", raising=False)
    monkeypatch.setenv("SUPABASE_URL", "https://exemplo.supabase.co")
    monkeypatch.setenv("SUPABASE_PUBLISHABLE_KEY", "sb_publishable_teste")

    at = AppTest.from_file("../app.py", default_timeout=15)
    at.run()
    assert not at.exception
    # Tela de login tem 2 abas: Entrar e Primeiro Acesso
    assert len(at.tabs) == 2
