import banco_questoes as bq
import database as db


def test_integridade_banco_questoes_lei_seca():
    ids = set()
    assert len(bq.QUESTOES_LEI_SECA) >= 25

    for q in bq.QUESTOES_LEI_SECA:
        assert q["id"] not in ids
        ids.add(q["id"])
        assert q["materia"] in db.MATERIAS_PCSP
        assert set(q["alternativas"].keys()) == {"A", "B", "C", "D", "E"}
        assert q["correta"] in {"A", "B", "C", "D", "E"}
        assert q["enunciado"].strip()
        assert q["diploma"].strip()
        assert q["artigo_literal"].strip()
        assert q["pegadinha"].strip()


def test_gerar_simulado_misto_e_por_materia():
    misto = bq.gerar_simulado("Todas (Simulado Misto Vunesp)", quantidade=10, seed=42)
    assert len(misto) == 10

    penal = bq.gerar_simulado("Direito Penal", quantidade=5, seed=42)
    assert len(penal) == 5
    assert all(q["materia"] == "Direito Penal" for q in penal)

    materias = bq.listar_materias_com_questoes()
    assert "Direito Penal" in materias
    assert "Direito Processual Penal" in materias
    assert "Legislação Especial" in materias
