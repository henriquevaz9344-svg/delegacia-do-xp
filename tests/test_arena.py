import arena_gamificada as arena


def test_combo_e_multiplicador_arena():
    assert arena.calcular_multiplicador_combo(0) == 1.0
    assert arena.calcular_multiplicador_combo(1) == 1.0
    assert arena.calcular_multiplicador_combo(2) == 1.5
    assert arena.calcular_multiplicador_combo(3) == 2.0
    assert arena.calcular_multiplicador_combo(5) == 3.0
    assert arena.xp_acerto_arena(1) == 10
    assert arena.xp_acerto_arena(2) == 15
    assert arena.xp_acerto_arena(3) == 20
    assert arena.xp_acerto_arena(5) == 30


def test_carregar_e_sortear_questoes_conteudo():
    questoes = arena.carregar_questoes_conteudo()
    assert len(questoes) >= 300
    materias = arena.listar_materias_arena()
    assert "Criminologia" in materias
    assert "Estatuto PC-SP / Lei 10.261" in materias

    for q in questoes:
        assert set(q["alternativas"].keys()) == {"A", "B", "C", "D", "E"}
        assert q["correta"] in {"A", "B", "C", "D", "E"}
        assert q["enunciado"].strip()
        assert q["comentario"].strip()

    rodada = arena.sortear_desafio_arena("Todas (Desafio Misto Vunesp)", quantidade=10, apenas_vunesp=True, seed=42)
    assert len(rodada) == 10
