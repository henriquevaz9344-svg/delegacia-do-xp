from datetime import date
import database as db
import supabase_client as sb


class FakeSupabaseStore:
    """Simula PostgREST em memória (GET/POST/PATCH/DELETE + upsert) para validar 100% da camada cloud."""

    def __init__(self) -> None:
        self.tables: dict[str, list[dict]] = {
            "sessoes": [],
            "questoes": [],
            "motivos_falha": [],
            "revisoes": [],
            "caderno_erros": [],
            "perfil_jogador": [],
        }
        self._seq = {k: 0 for k in self.tables}

    def _matches(self, row: dict, params) -> bool:
        for k, v in (params or []):
            if k in ("select", "order", "limit", "on_conflict"):
                continue
            if v.startswith("eq."):
                alvo = v[3:]
                if alvo == "true":
                    if row.get(k) is not True:
                        return False
                elif alvo == "false":
                    if row.get(k) is not False:
                        return False
                elif str(row.get(k)) != alvo:
                    return False
            elif v.startswith("gte."):
                if k == "moedas_gastas":
                    if int(row.get(k, 0)) < int(v[4:]):
                        return False
                elif str(row.get(k)) < v[4:]:
                    return False
            elif v.startswith("gt."):
                if int(row.get(k, 0)) <= int(v[3:]):
                    return False
            elif v.startswith("lte."):
                if str(row.get(k)) > v[4:]:
                    return False
        return True

    def __call__(self, session, method, table, params=None, body=None, prefer=None):
        method = method.upper()
        if method == "POST":
            if table == "perfil_jogador":
                self.tables[table] = [dict(body)]
                return [dict(body)]
            itens = body if isinstance(body, list) else [body]
            criados = []
            for item in itens:
                self._seq[table] += 1
                row = {"id": self._seq[table], **item}
                self.tables[table].append(row)
                criados.append(row)
            return criados

        if method == "PATCH":
            atualizados = []
            for row in self.tables[table]:
                if self._matches(row, params):
                    row.update(body)
                    atualizados.append(dict(row))
            return atualizados

        if method == "DELETE":
            mantidos = []
            apagados = []
            for row in self.tables[table]:
                if self._matches(row, params):
                    apagados.append(row)
                else:
                    mantidos.append(row)
            self.tables[table] = mantidos
            return apagados

        if method == "GET":
            rows = [dict(r) for r in self.tables[table] if self._matches(r, params)]
            if table != "perfil_jogador":
                rows.sort(key=lambda r: (str(r.get("data", r.get("data_revisao", ""))), int(r.get("id", 0))), reverse=True)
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
        "user_id": "uid-123",
        "user_email": "candidato@pcsp.gov.br",
    }
    hoje = date(2026, 12, 28)

    db.init_db(cloud=cloud)
    sid1 = db.registrar_sessao("Direito Penal", 200, "Normal", True, data="2026-12-27", cloud=cloud)
    sid2 = db.registrar_sessao("Informática", 20, "Modo Resgate", True, data="2026-12-28", cloud=cloud)
    qid = db.registrar_questoes("Direito Penal", 20, 18, data="2026-12-28", cloud=cloud)
    fid = db.registrar_falha("Cansaço", "Teste nuvem", data="2026-12-28", cloud=cloud)

    rev_ids = db.agendar_revisoes_sessao("Direito Penal", "Homicídio", data_origem="2026-12-27", cloud=cloud)
    assert len(rev_ids) == 3
    assert db.concluir_revisao(rev_ids[0], True, cloud=cloud) is True

    eid = db.registrar_erro_estudo("Direito Penal", "Pegadinha Vunesp", "Bizu certo", data="2026-12-28", cloud=cloud)
    assert db.marcar_erro_revisado(eid, True, cloud=cloud) is True

    assert sid1 == 1 and sid2 == 2 and qid == 1 and fid == 1
    assert db.obter_minutos_dia("2026-12-28", cloud=cloud) == 20
    assert db.calcular_streak(hoje=hoje, cloud=cloud) == 2

    # Compra acessório 3D na nuvem
    perfil = db.comprar_item_loja("oculos_taticos", hoje=hoje, cloud=cloud)
    assert "oculos_taticos" in perfil["itens_equipados"]

    # Edita e exclui lançamento individual
    assert db.atualizar_questoes(qid, "Informática", 20, 19, "2026-12-28", cloud=cloud) is True
    assert db.excluir_falha(fid, cloud=cloud) is True

    removidos = db.limpar_todos_dados(cloud=cloud)
    assert removidos["sessoes"] == 2
    assert removidos["revisoes"] == 3
    assert removidos["caderno_erros"] == 1
    assert db.obter_gamificacao(hoje=hoje, cloud=cloud)["xp_total"] == 0
