from datetime import date
import database as db
import supabase_client as sb


class FakeSupabaseStore:
    """Simula PostgREST em memória para validar 100% da camada cloud sem rede."""

    def __init__(self) -> None:
        self.tables: dict[str, list[dict]] = {
            "sessoes": [],
            "questoes": [],
            "motivos_falha": [],
        }
        self._seq = {"sessoes": 0, "questoes": 0, "motivos_falha": 0}

    def __call__(self, session, method, table, params=None, body=None, prefer=None):
        method = method.upper()
        if method == "POST":
            self._seq[table] += 1
            row = {"id": self._seq[table], **body}
            self.tables[table].append(row)
            return [row]

        if method == "DELETE":
            apagados = list(self.tables[table])
            self.tables[table].clear()
            return apagados

        if method == "GET":
            rows = list(self.tables[table])
            for k, v in (params or []):
                if k in ("select", "order", "limit"):
                    continue
                if v.startswith("eq."):
                    alvo = v[3:]
                    if alvo == "true":
                        rows = [r for r in rows if r.get(k) is True]
                    else:
                        rows = [r for r in rows if str(r.get(k)) == alvo]
                elif v.startswith("gte."):
                    rows = [r for r in rows if str(r.get(k)) >= v[4:]]
                elif v.startswith("lte."):
                    rows = [r for r in rows if str(r.get(k)) <= v[4:]]
            rows.sort(key=lambda r: (str(r.get("data", "")), int(r.get("id", 0))), reverse=True)
            for k, v in (params or []):
                if k == "limit":
                    rows = rows[: int(v)]
            return rows

        raise AssertionError(f"Método não esperado: {method}")


def test_fluxo_completo_cloud_store(monkeypatch):
    fake = FakeSupabaseStore()
    monkeypatch.setattr(sb, "rest_request", fake)
    cloud = {
        "url": "https://exemplo.supabase.co",
        "api_key": "sb_publishable_fake",
        "access_token": "jwt_fake",
        "refresh_token": "ref_fake",
        "user_email": "candidato@pcsp.gov.br",
    }
    hoje = date(2026, 12, 28)

    db.init_db(cloud=cloud)
    sid1 = db.registrar_sessao("Direito Penal", 50, "Normal", True, data="2026-12-27", cloud=cloud)
    sid2 = db.registrar_sessao("Informática", 20, "Modo Resgate", True, data="2026-12-28", cloud=cloud)
    qid = db.registrar_questoes("Direito Penal", 20, 18, data="2026-12-28", cloud=cloud)
    fid = db.registrar_falha("Cansaço", "Teste nuvem", data="2026-12-28", cloud=cloud)

    assert sid1 == 1 and sid2 == 2 and qid == 1 and fid == 1
    assert db.obter_minutos_dia("2026-12-28", cloud=cloud) == 20
    assert db.calcular_streak(hoje=hoje, cloud=cloud) == 2

    resumo = db.obter_resumo_semanal(hoje=hoje, cloud=cloud)
    assert len(resumo) == 7
    assert resumo[-1]["minutos"] == 20
    assert resumo[-2]["minutos"] == 50

    desempenho = db.obter_desempenho_materias(cloud=cloud)
    assert desempenho[0]["materia"] == "Direito Penal"
    assert desempenho[0]["taxa_acerto"] == 90.0

    recs = db.obter_recomendacoes_foco(hoje=hoje, cloud=cloud)
    assert len(recs) == len(db.MATERIAS_PCSP)

    gam = db.obter_gamificacao(hoje=hoje, cloud=cloud)
    assert gam["streak"] == 2
    assert gam["xp_total"] == (50 * 2 + 30) + (20 * 2 + 18 * 3) + (2 * 25)
    assert gam["humor_mascote"] == "foco"

    assert len(db.listar_sessoes_recentes(limite=5, cloud=cloud)) == 2
    assert len(db.listar_questoes_recentes(limite=5, cloud=cloud)) == 1
    assert len(db.listar_falhas_recentes(limite=5, cloud=cloud)) == 1

    removidos = db.limpar_todos_dados(cloud=cloud)
    assert removidos == {"sessoes": 2, "questoes": 1, "motivos_falha": 1}
    assert db.obter_gamificacao(hoje=hoje, cloud=cloud)["xp_total"] == 0
