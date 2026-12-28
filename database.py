"""Camada de persistência (SQLite local ou Supabase na nuvem) e métricas para PC-SP."""

from __future__ import annotations

from datetime import date, timedelta
import json
from pathlib import Path
import sqlite3
from typing import Any

import supabase_client as sb

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "estudos.db"

META_DIARIA_MINUTOS = 240
MAX_ESCUDOS_OFENSIVA = 3

MATERIAS_PCSP: tuple[str, ...] = (
    "Língua Portuguesa",
    "Direito Penal",
    "Direito Processual Penal",
    "Legislação Especial",
    "Direito Constitucional",
    "Direito Administrativo",
    "Direitos Humanos",
    "Criminologia",
    "Informática",
    "Raciocínio Lógico (RLM)",
    "Atualidades",
)

# Peso estratégico no edital PC-SP (Investigador e Escrivão - Vunesp): 3=Alto, 2=Médio, 1=Complementar
PESO_EDITAL_PCSP: dict[str, int] = {
    "Língua Portuguesa": 3,
    "Direito Penal": 3,
    "Direito Processual Penal": 3,
    "Informática": 3,
    "Legislação Especial": 3,
    "Direito Constitucional": 2,
    "Direito Administrativo": 2,
    "Raciocínio Lógico (RLM)": 2,
    "Criminologia": 2,
    "Direitos Humanos": 1,
    "Atualidades": 1,
}

# Carreira gamificada PC-SP: (nivel, xp_minimo, patente, icone)
PATENTES_PCSP: tuple[tuple[int, int, str, str], ...] = (
    (1, 0, "Candidato", "🔰"),
    (2, 250, "Aluno Acadepol", "📋"),
    (3, 700, "Agente de Campo", "🔎"),
    (4, 1500, "Escrivão Sênior", "📝"),
    (5, 2800, "Investigador Classe Especial", "🕵️"),
    (6, 4800, "Inspetor Chefe", "🛡️"),
    (7, 8000, "Delegado Titular", "⭐"),
)

# Catálogo da Lojinha 3D & Itens Táticos
ITENS_LOJA: tuple[dict[str, Any], ...] = (
    {
        "id": "oculos_taticos",
        "nome": "Óculos Escuros Táticos",
        "icone": "🕶️",
        "preco": 80,
        "tipo": "acessorio",
        "descricao": "Lentes escuras espelhadas em 3D no Inspetor Caramelo.",
    },
    {
        "id": "caneca_cafe",
        "nome": "Caneca Café & Edital",
        "icone": "☕",
        "preco": 100,
        "tipo": "acessorio",
        "descricao": "Caneca 3D fumegante para plantões de madrugada.",
    },
    {
        "id": "escudo_ofensiva",
        "nome": "Escudo de Ofensiva",
        "icone": "🛡️",
        "preco": 120,
        "tipo": "escudo",
        "descricao": "Protege 1 dia de imprevisto sem quebrar sua ofensiva (máx. 3).",
    },
    {
        "id": "colete_pcsp",
        "nome": "Colete Balístico PC-SP",
        "icone": "🦺",
        "preco": 150,
        "tipo": "acessorio",
        "descricao": "Colete tático blindado 3D com faixa dourada no torso.",
    },
    {
        "id": "aura_dourada",
        "nome": "Aura Dourada Lendária",
        "icone": "✨",
        "preco": 220,
        "tipo": "acessorio",
        "descricao": "Anéis dourados 3D giratórios + partículas ao redor do mascote.",
    },
)

ITENS_LOJA_MAP: dict[str, dict[str, Any]] = {item["id"]: item for item in ITENS_LOJA}

ETAPAS_REVISAO: tuple[tuple[str, int], ...] = (
    ("24h", 1),
    ("7d", 7),
    ("30d", 30),
)

TIPOS_SESSAO: tuple[str, ...] = ("Normal", "Modo Resgate")

MOTIVOS_FALHA: tuple[str, ...] = (
    "Cansaço",
    "Distração",
    "Imprevisto",
    "Procrastinação",
)

DIAS_SEMANA_PT: tuple[str, ...] = ("Seg", "Ter", "Qua", "Qui", "Sex", "Sáb", "Dom")


def _connect(db_path: Path | str | None = None) -> sqlite3.Connection:
    target = DB_PATH if db_path is None else db_path
    conn = sqlite3.connect(str(target))
    conn.row_factory = sqlite3.Row
    return conn


def _parse_json_list(val: Any) -> list[str]:
    if isinstance(val, list):
        return [str(x) for x in val]
    if isinstance(val, str) and val.strip():
        try:
            parsed = json.loads(val)
            if isinstance(parsed, list):
                return [str(x) for x in parsed]
        except ValueError:
            pass
    return []


def init_db(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> None:
    """Cria as tabelas SQLite locais se não estiver usando o modo nuvem."""
    if cloud is not None:
        return
    with _connect(db_path) as conn:
        conn.executescript(
            """
            CREATE TABLE IF NOT EXISTS sessoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                materia TEXT NOT NULL,
                duracao_minutos INTEGER NOT NULL CHECK(duracao_minutos > 0),
                tipo_sessao TEXT NOT NULL CHECK(tipo_sessao IN ('Normal', 'Modo Resgate')),
                concluida INTEGER NOT NULL CHECK(concluida IN (0, 1))
            );

            CREATE TABLE IF NOT EXISTS questoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                materia TEXT NOT NULL,
                total_feitas INTEGER NOT NULL CHECK(total_feitas > 0),
                acertos INTEGER NOT NULL CHECK(acertos >= 0 AND acertos <= total_feitas)
            );

            CREATE TABLE IF NOT EXISTS motivos_falha (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                motivo TEXT NOT NULL CHECK(motivo IN ('Cansaço', 'Distração', 'Imprevisto', 'Procrastinação')),
                observacao TEXT DEFAULT ''
            );

            CREATE TABLE IF NOT EXISTS revisoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                materia TEXT NOT NULL,
                topico TEXT NOT NULL DEFAULT '',
                data_origem TEXT NOT NULL,
                data_revisao TEXT NOT NULL,
                etapa TEXT NOT NULL CHECK(etapa IN ('24h', '7d', '30d')),
                concluida INTEGER NOT NULL DEFAULT 0 CHECK(concluida IN (0, 1))
            );

            CREATE TABLE IF NOT EXISTS caderno_erros (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                data TEXT NOT NULL,
                materia TEXT NOT NULL,
                topico TEXT NOT NULL DEFAULT '',
                erro_pegadinha TEXT NOT NULL,
                correcao TEXT NOT NULL DEFAULT '',
                revisado INTEGER NOT NULL DEFAULT 0 CHECK(revisado IN (0, 1))
            );

            CREATE TABLE IF NOT EXISTS perfil_jogador (
                id INTEGER PRIMARY KEY CHECK(id = 1),
                moedas_gastas INTEGER NOT NULL DEFAULT 0 CHECK(moedas_gastas >= 0),
                escudos_ofensiva INTEGER NOT NULL DEFAULT 0 CHECK(escudos_ofensiva >= 0),
                itens_comprados TEXT NOT NULL DEFAULT '[]',
                itens_equipados TEXT NOT NULL DEFAULT '[]',
                escudos_usados_datas TEXT NOT NULL DEFAULT '[]'
            );

            CREATE INDEX IF NOT EXISTS idx_sessoes_data ON sessoes(data);
            CREATE INDEX IF NOT EXISTS idx_questoes_materia ON questoes(materia);
            CREATE INDEX IF NOT EXISTS idx_falhas_data ON motivos_falha(data);
            CREATE INDEX IF NOT EXISTS idx_revisoes_data ON revisoes(data_revisao);
            CREATE INDEX IF NOT EXISTS idx_erros_materia ON caderno_erros(materia);
            """
        )


# =============================================================================
# SESSÕES, QUESTÕES E FALHAS (CRUD COMPLETO + EDIÇÃO/EXCLUSÃO)
# =============================================================================


def registrar_sessao(
    materia: str,
    duracao_minutos: int,
    tipo_sessao: str = "Normal",
    concluida: bool = True,
    data: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Registra uma sessão de estudo (nuvem ou SQLite) e retorna o ID criado."""
    materia_limpa = (materia or "").strip()
    if not materia_limpa:
        raise ValueError("A matéria é obrigatória.")
    if not isinstance(duracao_minutos, int) or duracao_minutos <= 0:
        raise ValueError("A duração em minutos deve ser um número inteiro positivo.")
    if tipo_sessao not in TIPOS_SESSAO:
        raise ValueError(f"Tipo de sessão inválido: {tipo_sessao!r}. Use {TIPOS_SESSAO}.")

    data_iso = data or date.today().isoformat()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "POST",
            "sessoes",
            body={
                "data": data_iso,
                "materia": materia_limpa,
                "duracao_minutos": duracao_minutos,
                "tipo_sessao": tipo_sessao,
                "concluida": bool(concluida),
            },
            prefer="return=representation",
        )
        return int(rows[0]["id"]) if rows else 0

    concluida_int = 1 if concluida else 0
    with _connect(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO sessoes (data, materia, duracao_minutos, tipo_sessao, concluida)
            VALUES (?, ?, ?, ?, ?)
            """,
            (data_iso, materia_limpa, duracao_minutos, tipo_sessao, concluida_int),
        )
        return int(cur.lastrowid)


def excluir_sessao(
    sessao_id: int,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Remove uma sessão específica pelo ID."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "DELETE",
            "sessoes",
            params=[("id", f"eq.{int(sessao_id)}")],
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute("DELETE FROM sessoes WHERE id = ?", (int(sessao_id),))
        return cur.rowcount > 0


def registrar_questoes(
    materia: str,
    total_feitas: int,
    acertos: int,
    data: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Registra um bloco de questões resolvidas com validação de limites."""
    materia_limpa = (materia or "").strip()
    if not materia_limpa:
        raise ValueError("A matéria é obrigatória.")
    if not isinstance(total_feitas, int) or total_feitas <= 0:
        raise ValueError("O total de questões feitas deve ser maior que zero.")
    if not isinstance(acertos, int) or acertos < 0 or acertos > total_feitas:
        raise ValueError("Os acertos devem estar entre 0 e o total de questões feitas.")

    data_iso = data or date.today().isoformat()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "POST",
            "questoes",
            body={
                "data": data_iso,
                "materia": materia_limpa,
                "total_feitas": total_feitas,
                "acertos": acertos,
            },
            prefer="return=representation",
        )
        return int(rows[0]["id"]) if rows else 0

    with _connect(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO questoes (data, materia, total_feitas, acertos)
            VALUES (?, ?, ?, ?)
            """,
            (data_iso, materia_limpa, total_feitas, acertos),
        )
        return int(cur.lastrowid)


def atualizar_questoes(
    questao_id: int,
    materia: str,
    total_feitas: int,
    acertos: int,
    data: str,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Atualiza um bloco de questões existente com validação."""
    materia_limpa = (materia or "").strip()
    if not materia_limpa:
        raise ValueError("A matéria é obrigatória.")
    if not isinstance(total_feitas, int) or total_feitas <= 0:
        raise ValueError("O total de questões feitas deve ser maior que zero.")
    if not isinstance(acertos, int) or acertos < 0 or acertos > total_feitas:
        raise ValueError("Os acertos devem estar entre 0 e o total de questões feitas.")

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "PATCH",
            "questoes",
            params=[("id", f"eq.{int(questao_id)}")],
            body={
                "data": data,
                "materia": materia_limpa,
                "total_feitas": total_feitas,
                "acertos": acertos,
            },
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute(
            """
            UPDATE questoes
            SET data = ?, materia = ?, total_feitas = ?, acertos = ?
            WHERE id = ?
            """,
            (data, materia_limpa, total_feitas, acertos, int(questao_id)),
        )
        return cur.rowcount > 0


def excluir_questoes(
    questao_id: int,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Remove um bloco de questões específico pelo ID."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "DELETE",
            "questoes",
            params=[("id", f"eq.{int(questao_id)}")],
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute("DELETE FROM questoes WHERE id = ?", (int(questao_id),))
        return cur.rowcount > 0


def registrar_falha(
    motivo: str,
    observacao: str = "",
    data: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Registra um motivo de falha ou pulo de sessão para diagnóstico comportamental."""
    if motivo not in MOTIVOS_FALHA:
        raise ValueError(f"Motivo inválido: {motivo!r}. Use {MOTIVOS_FALHA}.")

    data_iso = data or date.today().isoformat()
    obs_limpa = (observacao or "").strip()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "POST",
            "motivos_falha",
            body={
                "data": data_iso,
                "motivo": motivo,
                "observacao": obs_limpa,
            },
            prefer="return=representation",
        )
        return int(rows[0]["id"]) if rows else 0

    with _connect(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO motivos_falha (data, motivo, observacao)
            VALUES (?, ?, ?)
            """,
            (data_iso, motivo, obs_limpa),
        )
        return int(cur.lastrowid)


def excluir_falha(
    falha_id: int,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Remove um registro de falha específico pelo ID."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "DELETE",
            "motivos_falha",
            params=[("id", f"eq.{int(falha_id)}")],
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute("DELETE FROM motivos_falha WHERE id = ?", (int(falha_id),))
        return cur.rowcount > 0


# =============================================================================
# REVISÃO ESPAÇADA AUTOMÁTICA (24h / 7d / 30d)
# =============================================================================


def agendar_revisoes_sessao(
    materia: str,
    topico: str = "",
    data_origem: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[int]:
    """Cria automaticamente revisões para +1 dia (24h), +7 dias e +30 dias."""
    materia_limpa = (materia or "").strip()
    if not materia_limpa:
        raise ValueError("A matéria é obrigatória para agendar revisões.")

    origem = date.fromisoformat(data_origem) if data_origem else date.today()
    origem_iso = origem.isoformat()
    topico_limpo = (topico or "").strip()

    registros = [
        {
            "materia": materia_limpa,
            "topico": topico_limpo,
            "data_origem": origem_iso,
            "data_revisao": (origem + timedelta(days=dias)).isoformat(),
            "etapa": etapa,
            "concluida": False,
        }
        for etapa, dias in ETAPAS_REVISAO
    ]

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "POST",
            "revisoes",
            body=registros,
            prefer="return=representation",
        )
        return [int(r["id"]) for r in (rows or [])]

    ids: list[int] = []
    with _connect(db_path) as conn:
        for reg in registros:
            cur = conn.execute(
                """
                INSERT INTO revisoes (materia, topico, data_origem, data_revisao, etapa, concluida)
                VALUES (?, ?, ?, ?, ?, 0)
                """,
                (
                    reg["materia"],
                    reg["topico"],
                    reg["data_origem"],
                    reg["data_revisao"],
                    reg["etapa"],
                ),
            )
            ids.append(int(cur.lastrowid))
    return ids


def listar_revisoes(
    hoje: date | None = None,
    apenas_pendentes: bool = True,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Lista revisões espaçadas classificadas em atrasada, hoje, futura ou concluida."""
    ref_iso = (hoje or date.today()).isoformat()

    if cloud is not None:
        params: list[tuple[str, str]] = [
            ("select", "id,materia,topico,data_origem,data_revisao,etapa,concluida"),
            ("order", "data_revisao.asc,id.asc"),
        ]
        if apenas_pendentes:
            params.append(("concluida", "eq.false"))
        raw_rows = sb.rest_request(cloud, "GET", "revisoes", params=params) or []
    else:
        with _connect(db_path) as conn:
            sql = """
                SELECT id, materia, topico, data_origem, data_revisao, etapa, concluida
                FROM revisoes
            """
            if apenas_pendentes:
                sql += " WHERE concluida = 0"
            sql += " ORDER BY data_revisao ASC, id ASC"
            raw_rows = [dict(r) for r in conn.execute(sql).fetchall()]

    resultado: list[dict[str, Any]] = []
    for r in raw_rows:
        concluida = bool(r["concluida"])
        data_rev = str(r["data_revisao"])[:10]
        if concluida:
            status = "concluida"
        elif data_rev < ref_iso:
            status = "atrasada"
        elif data_rev == ref_iso:
            status = "hoje"
        else:
            status = "futura"
        resultado.append(
            {
                "id": int(r["id"]),
                "materia": r["materia"],
                "topico": r.get("topico") or "",
                "data_origem": str(r["data_origem"])[:10],
                "data_revisao": data_rev,
                "etapa": r["etapa"],
                "concluida": concluida,
                "status": status,
            }
        )
    return resultado


def concluir_revisao(
    revisao_id: int,
    concluida: bool = True,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Marca uma revisão espaçada como concluída (ou pendente)."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "PATCH",
            "revisoes",
            params=[("id", f"eq.{int(revisao_id)}")],
            body={"concluida": bool(concluida)},
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute(
            "UPDATE revisoes SET concluida = ? WHERE id = ?",
            (1 if concluida else 0, int(revisao_id)),
        )
        return cur.rowcount > 0


def excluir_revisao(
    revisao_id: int,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Exclui uma revisão específica."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "DELETE",
            "revisoes",
            params=[("id", f"eq.{int(revisao_id)}")],
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute("DELETE FROM revisoes WHERE id = ?", (int(revisao_id),))
        return cur.rowcount > 0


# =============================================================================
# CADERNO DE ERROS DE BOLSO (VUNESP / PC-SP)
# =============================================================================


def registrar_erro_estudo(
    materia: str,
    erro_pegadinha: str,
    correcao: str = "",
    topico: str = "",
    data: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Adiciona uma anotação rápida no Caderno de Erros."""
    materia_limpa = (materia or "").strip()
    erro_limpo = (erro_pegadinha or "").strip()
    if not materia_limpa:
        raise ValueError("A matéria é obrigatória.")
    if not erro_limpo:
        raise ValueError("Descreva o erro ou pegadinha encontrada.")

    data_iso = data or date.today().isoformat()
    topico_limpo = (topico or "").strip()
    correcao_limpa = (correcao or "").strip()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "POST",
            "caderno_erros",
            body={
                "data": data_iso,
                "materia": materia_limpa,
                "topico": topico_limpo,
                "erro_pegadinha": erro_limpo,
                "correcao": correcao_limpa,
                "revisado": False,
            },
            prefer="return=representation",
        )
        return int(rows[0]["id"]) if rows else 0

    with _connect(db_path) as conn:
        cur = conn.execute(
            """
            INSERT INTO caderno_erros (data, materia, topico, erro_pegadinha, correcao, revisado)
            VALUES (?, ?, ?, ?, ?, 0)
            """,
            (data_iso, materia_limpa, topico_limpo, erro_limpo, correcao_limpa),
        )
        return int(cur.lastrowid)


def listar_erros_estudo(
    materia: str | None = None,
    apenas_nao_revisados: bool = False,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Lista anotações do Caderno de Erros com filtros opcionais."""
    if cloud is not None:
        params: list[tuple[str, str]] = [
            ("select", "id,data,materia,topico,erro_pegadinha,correcao,revisado"),
            ("order", "revisado.asc,data.desc,id.desc"),
        ]
        if materia and materia != "Todas":
            params.append(("materia", f"eq.{materia}"))
        if apenas_nao_revisados:
            params.append(("revisado", "eq.false"))
        raw_rows = sb.rest_request(cloud, "GET", "caderno_erros", params=params) or []
    else:
        clauses: list[str] = []
        args: list[Any] = []
        if materia and materia != "Todas":
            clauses.append("materia = ?")
            args.append(materia)
        if apenas_nao_revisados:
            clauses.append("revisado = 0")
        where = f"WHERE {' AND '.join(clauses)}" if clauses else ""
        with _connect(db_path) as conn:
            raw_rows = [
                dict(r)
                for r in conn.execute(
                    f"""
                    SELECT id, data, materia, topico, erro_pegadinha, correcao, revisado
                    FROM caderno_erros
                    {where}
                    ORDER BY revisado ASC, data DESC, id DESC
                    """,
                    args,
                ).fetchall()
            ]

    return [
        {
            "id": int(r["id"]),
            "data": str(r["data"])[:10],
            "materia": r["materia"],
            "topico": r.get("topico") or "",
            "erro_pegadinha": r["erro_pegadinha"],
            "correcao": r.get("correcao") or "",
            "revisado": bool(r["revisado"]),
        }
        for r in raw_rows
    ]


def marcar_erro_revisado(
    erro_id: int,
    revisado: bool = True,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Marca um item do Caderno de Erros como dominado/revisado."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "PATCH",
            "caderno_erros",
            params=[("id", f"eq.{int(erro_id)}")],
            body={"revisado": bool(revisado)},
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute(
            "UPDATE caderno_erros SET revisado = ? WHERE id = ?",
            (1 if revisado else 0, int(erro_id)),
        )
        return cur.rowcount > 0


def excluir_erro_estudo(
    erro_id: int,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> bool:
    """Exclui uma anotação do Caderno de Erros."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "DELETE",
            "caderno_erros",
            params=[("id", f"eq.{int(erro_id)}")],
            prefer="return=representation",
        )
        return bool(rows)

    with _connect(db_path) as conn:
        cur = conn.execute("DELETE FROM caderno_erros WHERE id = ?", (int(erro_id),))
        return cur.rowcount > 0


# =============================================================================
# PERFIL GAMIFICADO, MOEDAS TÁTICAS, LOJINHA 3D E ESCUDOS DE OFENSIVA
# =============================================================================


def _perfil_padrao() -> dict[str, Any]:
    return {
        "moedas_gastas": 0,
        "escudos_ofensiva": 0,
        "itens_comprados": [],
        "itens_equipados": [],
        "escudos_usados_datas": [],
    }


def obter_perfil_jogador(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Carrega inventário da lojinha 3D, moedas gastas e escudos de ofensiva."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "perfil_jogador",
            params=[
                ("select", "moedas_gastas,escudos_ofensiva,itens_comprados,itens_equipados,escudos_usados_datas"),
                ("limit", "1"),
            ],
        )
        if not rows:
            return _perfil_padrao()
        row = rows[0]
        return {
            "moedas_gastas": int(row.get("moedas_gastas") or 0),
            "escudos_ofensiva": int(row.get("escudos_ofensiva") or 0),
            "itens_comprados": _parse_json_list(row.get("itens_comprados")),
            "itens_equipados": _parse_json_list(row.get("itens_equipados")),
            "escudos_usados_datas": _parse_json_list(row.get("escudos_usados_datas")),
        }

    with _connect(db_path) as conn:
        has_tbl = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='perfil_jogador'"
        ).fetchone()
        if not has_tbl:
            return _perfil_padrao()
        row = conn.execute(
            """
            SELECT moedas_gastas, escudos_ofensiva, itens_comprados, itens_equipados, escudos_usados_datas
            FROM perfil_jogador
            WHERE id = 1
            """
        ).fetchone()
        if not row:
            return _perfil_padrao()
        return {
            "moedas_gastas": int(row["moedas_gastas"]),
            "escudos_ofensiva": int(row["escudos_ofensiva"]),
            "itens_comprados": _parse_json_list(row["itens_comprados"]),
            "itens_equipados": _parse_json_list(row["itens_equipados"]),
            "escudos_usados_datas": _parse_json_list(row["escudos_usados_datas"]),
        }


def _salvar_perfil_jogador(
    perfil: dict[str, Any],
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> None:
    if cloud is not None:
        body: dict[str, Any] = {
            "moedas_gastas": int(perfil["moedas_gastas"]),
            "escudos_ofensiva": int(perfil["escudos_ofensiva"]),
            "itens_comprados": list(perfil["itens_comprados"]),
            "itens_equipados": list(perfil["itens_equipados"]),
            "escudos_usados_datas": list(perfil["escudos_usados_datas"]),
        }
        if cloud.get("user_id"):
            body["user_id"] = cloud["user_id"]
        sb.rest_request(
            cloud,
            "POST",
            "perfil_jogador",
            params=[("on_conflict", "user_id")],
            body=body,
            prefer="resolution=merge-duplicates,return=representation",
        )
        return

    with _connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO perfil_jogador (
                id, moedas_gastas, escudos_ofensiva, itens_comprados, itens_equipados, escudos_usados_datas
            )
            VALUES (1, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                moedas_gastas = excluded.moedas_gastas,
                escudos_ofensiva = excluded.escudos_ofensiva,
                itens_comprados = excluded.itens_comprados,
                itens_equipados = excluded.itens_equipados,
                escudos_usados_datas = excluded.escudos_usados_datas
            """,
            (
                int(perfil["moedas_gastas"]),
                int(perfil["escudos_ofensiva"]),
                json.dumps(list(perfil["itens_comprados"])),
                json.dumps(list(perfil["itens_equipados"])),
                json.dumps(list(perfil["escudos_usados_datas"])),
            ),
        )


def comprar_item_loja(
    item_id: str,
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Compra um acessório 3D ou Escudo de Ofensiva usando Moedas Táticas."""
    item = ITENS_LOJA_MAP.get(item_id)
    if not item:
        raise ValueError(f"Item de loja desconhecido: {item_id!r}.")

    gam = obter_gamificacao(hoje=hoje, db_path=db_path, cloud=cloud)
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)

    if gam["moedas_saldo"] < item["preco"]:
        faltam = item["preco"] - gam["moedas_saldo"]
        raise ValueError(f"Saldo insuficiente! Faltam {faltam} Moedas Táticas.")

    if item["tipo"] == "escudo":
        if perfil["escudos_ofensiva"] >= MAX_ESCUDOS_OFENSIVA:
            raise ValueError(f"Você já atingiu o limite máximo de {MAX_ESCUDOS_OFENSIVA} escudos no inventário.")
        perfil["escudos_ofensiva"] += 1
    else:
        if item_id in perfil["itens_comprados"]:
            raise ValueError("Você já possui este acessório 3D.")
        perfil["itens_comprados"].append(item_id)
        if item_id not in perfil["itens_equipados"]:
            perfil["itens_equipados"].append(item_id)

    perfil["moedas_gastas"] += int(item["preco"])
    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    return perfil


def alternar_equipar_item(
    item_id: str,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[str]:
    """Equipa ou desequipa um acessório 3D já comprado pelo usuário."""
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    if item_id not in perfil["itens_comprados"]:
        raise ValueError("Compre este item antes de equipar.")

    if item_id in perfil["itens_equipados"]:
        perfil["itens_equipados"] = [x for x in perfil["itens_equipados"] if x != item_id]
    else:
        perfil["itens_equipados"].append(item_id)

    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    return perfil["itens_equipados"]


def usar_escudo_ofensiva(
    data_proteger: str | None = None,
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Consome 1 Escudo de Ofensiva para proteger um dia perdido (padrão: ontem)."""
    ref = hoje or date.today()
    alvo_iso = data_proteger or (ref - timedelta(days=1)).isoformat()

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    if perfil["escudos_ofensiva"] <= 0:
        raise ValueError("Você não tem Escudos de Ofensiva disponíveis. Compre na Lojinha 3D!")
    if alvo_iso in perfil["escudos_usados_datas"]:
        raise ValueError("Esta data já está protegida por um escudo.")

    perfil["escudos_ofensiva"] -= 1
    perfil["escudos_usados_datas"].append(alvo_iso)
    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    return perfil


# =============================================================================
# CONSULTAS, MÉTRICAS, RECOMENDAÇÕES E GAMIFICAÇÃO
# =============================================================================


def obter_minutos_dia(
    data: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Retorna o total de minutos concluídos na data informada (padrão: hoje)."""
    data_iso = data or date.today().isoformat()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "sessoes",
            params=[
                ("select", "duracao_minutos"),
                ("data", f"eq.{data_iso}"),
                ("concluida", "eq.true"),
            ],
        )
        return sum(int(r["duracao_minutos"]) for r in (rows or []))

    with _connect(db_path) as conn:
        row = conn.execute(
            """
            SELECT COALESCE(SUM(duracao_minutos), 0) AS total
            FROM sessoes
            WHERE data = ? AND concluida = 1
            """,
            (data_iso,),
        ).fetchone()
    return int(row["total"])


def _calcular_streak_de_dias(
    dias_com_estudo: set[str],
    ref: date,
    dias_protegidos: set[str] | None = None,
) -> int:
    dias_validos = set(dias_com_estudo) | set(dias_protegidos or ())
    if not dias_validos:
        return 0
    if ref.isoformat() in dias_validos:
        cursor = ref
    elif (ref - timedelta(days=1)).isoformat() in dias_validos:
        cursor = ref - timedelta(days=1)
    else:
        return 0

    streak = 0
    while cursor.isoformat() in dias_validos:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def calcular_streak(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Calcula a ofensiva (Streak) pela Regra 1 (Zero Dias Zerados + Escudos).

    Qualquer sessão concluída no dia (Normal ou Modo Resgate) ou dia protegido
    por Escudo de Ofensiva mantém a corrente viva.
    """
    ref = hoje or date.today()
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    dias_escudo = set(perfil["escudos_usados_datas"])

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "sessoes",
            params=[("select", "data"), ("concluida", "eq.true")],
        )
        dias_com_estudo = {str(r["data"])[:10] for r in (rows or [])}
        return _calcular_streak_de_dias(dias_com_estudo, ref, dias_protegidos=dias_escudo)

    with _connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT DISTINCT data
            FROM sessoes
            WHERE concluida = 1
            """
        ).fetchall()

    dias_com_estudo = {row["data"] for row in rows}
    return _calcular_streak_de_dias(dias_com_estudo, ref, dias_protegidos=dias_escudo)


def obter_resumo_semanal(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Retorna os últimos 7 dias em ordem cronológica com minutos concluídos."""
    ref = hoje or date.today()
    inicio = ref - timedelta(days=6)

    mapa: dict[str, tuple[int, int]] = {}
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "sessoes",
            params=[
                ("select", "data,duracao_minutos"),
                ("concluida", "eq.true"),
                ("data", f"gte.{inicio.isoformat()}"),
                ("data", f"lte.{ref.isoformat()}"),
            ],
        )
        for r in rows or []:
            dia_key = str(r["data"])[:10]
            min_atual, qtd_atual = mapa.get(dia_key, (0, 0))
            mapa[dia_key] = (min_atual + int(r["duracao_minutos"]), qtd_atual + 1)
    else:
        with _connect(db_path) as conn:
            rows = conn.execute(
                """
                SELECT
                    data,
                    COALESCE(SUM(duracao_minutos), 0) AS minutos,
                    COUNT(*) AS qtd_sessoes
                FROM sessoes
                WHERE concluida = 1 AND data BETWEEN ? AND ?
                GROUP BY data
                """,
                (inicio.isoformat(), ref.isoformat()),
            ).fetchall()
        mapa = {row["data"]: (int(row["minutos"]), int(row["qtd_sessoes"])) for row in rows}

    resultado: list[dict[str, Any]] = []
    for offset in range(7):
        dia = inicio + timedelta(days=offset)
        dia_iso = dia.isoformat()
        minutos, qtd = mapa.get(dia_iso, (0, 0))
        label = f"{DIAS_SEMANA_PT[dia.weekday()]} {dia.strftime('%d/%m')}"
        resultado.append(
            {
                "data": dia_iso,
                "label": label,
                "minutos": minutos,
                "qtd_sessoes": qtd,
            }
        )
    return resultado


def _agregar_desempenho_questoes(rows: list[dict[str, Any]]) -> list[dict[str, Any]]:
    acumulado: dict[str, list[int]] = {}
    for row in rows:
        mat = row["materia"]
        tot, ac = acumulado.get(mat, [0, 0])
        acumulado[mat] = [tot + int(row["total_feitas"]), ac + int(row["acertos"])]

    resumo: list[dict[str, Any]] = []
    for materia, (total, acertos) in acumulado.items():
        taxa = round((acertos / total) * 100.0, 1) if total > 0 else 0.0
        resumo.append(
            {
                "materia": materia,
                "total_feitas": total,
                "acertos": acertos,
                "erros": total - acertos,
                "taxa_acerto": taxa,
            }
        )
    resumo.sort(key=lambda item: (item["taxa_acerto"], -item["total_feitas"], item["materia"]))
    return resumo


def obter_desempenho_materias(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Agrega questões e taxa de acerto (%) por matéria, da menor para a maior."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "questoes",
            params=[("select", "materia,total_feitas,acertos")],
        )
        return _agregar_desempenho_questoes(rows or [])

    with _connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT
                materia,
                SUM(total_feitas) AS total_feitas,
                SUM(acertos) AS acertos
            FROM questoes
            GROUP BY materia
            """
        ).fetchall()

    return _agregar_desempenho_questoes([dict(r) for r in rows])


def listar_sessoes_recentes(
    limite: int = 10,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Retorna as sessões mais recentes para conferência na aba Foco."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "sessoes",
            params=[
                ("select", "id,data,materia,duracao_minutos,tipo_sessao,concluida"),
                ("order", "data.desc,id.desc"),
                ("limit", str(limite)),
            ],
        )
        return [
            {
                "id": int(r["id"]),
                "data": str(r["data"])[:10],
                "materia": r["materia"],
                "duracao_minutos": int(r["duracao_minutos"]),
                "tipo_sessao": r["tipo_sessao"],
                "concluida": int(bool(r["concluida"])),
            }
            for r in (rows or [])
        ]

    with _connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, data, materia, duracao_minutos, tipo_sessao, concluida
            FROM sessoes
            ORDER BY data DESC, id DESC
            LIMIT ?
            """,
            (limite,),
        ).fetchall()
    return [dict(row) for row in rows]


def listar_questoes_recentes(
    limite: int = 20,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Retorna os blocos de questões mais recentes com percentual calculado."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "questoes",
            params=[
                ("select", "id,data,materia,total_feitas,acertos"),
                ("order", "data.desc,id.desc"),
                ("limit", str(limite)),
            ],
        )
        itens: list[dict[str, Any]] = []
        for r in rows or []:
            total_f = int(r["total_feitas"])
            ac = int(r["acertos"])
            itens.append(
                {
                    "id": int(r["id"]),
                    "data": str(r["data"])[:10],
                    "materia": r["materia"],
                    "total_feitas": total_f,
                    "acertos": ac,
                    "taxa_acerto": round((ac / total_f) * 100.0, 1),
                }
            )
        return itens

    with _connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, data, materia, total_feitas, acertos
            FROM questoes
            ORDER BY data DESC, id DESC
            LIMIT ?
            """,
            (limite,),
        ).fetchall()
    itens = []
    for row in rows:
        item = dict(row)
        item["taxa_acerto"] = round((item["acertos"] / item["total_feitas"]) * 100.0, 1)
        itens.append(item)
    return itens


def listar_falhas_recentes(
    limite: int = 10,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Retorna os registros mais recentes de falhas/pulos."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "motivos_falha",
            params=[
                ("select", "id,data,motivo,observacao"),
                ("order", "data.desc,id.desc"),
                ("limit", str(limite)),
            ],
        )
        return [
            {
                "id": int(r["id"]),
                "data": str(r["data"])[:10],
                "motivo": r["motivo"],
                "observacao": r.get("observacao") or "",
            }
            for r in (rows or [])
        ]

    with _connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT id, data, motivo, observacao
            FROM motivos_falha
            ORDER BY data DESC, id DESC
            LIMIT ?
            """,
            (limite,),
        ).fetchall()
    return [dict(row) for row in rows]


def obter_recomendacoes_foco(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Calcula índice de prioridade (0-100) e recomendação prática por matéria da PC-SP."""
    ref = hoje or date.today()
    inicio_7d = (ref - timedelta(days=6)).isoformat()
    fim_7d = ref.isoformat()

    sessoes_7d: dict[str, int] = {}
    ultima_sessao: dict[str, str] = {}
    questoes_map: dict[str, tuple[int, int]] = {}

    if cloud is not None:
        sessoes_rows = sb.rest_request(
            cloud,
            "GET",
            "sessoes",
            params=[
                ("select", "data,materia,duracao_minutos"),
                ("concluida", "eq.true"),
            ],
        )
        for r in sessoes_rows or []:
            dia_s = str(r["data"])[:10]
            mat = r["materia"]
            if inicio_7d <= dia_s <= fim_7d:
                sessoes_7d[mat] = sessoes_7d.get(mat, 0) + int(r["duracao_minutos"])
            if mat not in ultima_sessao or dia_s > ultima_sessao[mat]:
                ultima_sessao[mat] = dia_s

        questoes_rows = sb.rest_request(
            cloud,
            "GET",
            "questoes",
            params=[("select", "materia,total_feitas,acertos")],
        )
        for r in questoes_rows or []:
            mat = r["materia"]
            tot, ac = questoes_map.get(mat, (0, 0))
            questoes_map[mat] = (tot + int(r["total_feitas"]), ac + int(r["acertos"]))
    else:
        with _connect(db_path) as conn:
            sessoes_7d = {
                row["materia"]: int(row["minutos"])
                for row in conn.execute(
                    """
                    SELECT materia, COALESCE(SUM(duracao_minutos), 0) AS minutos
                    FROM sessoes
                    WHERE concluida = 1 AND data BETWEEN ? AND ?
                    GROUP BY materia
                    """,
                    (inicio_7d, fim_7d),
                ).fetchall()
            }
            ultima_sessao = {
                row["materia"]: row["ultima_data"]
                for row in conn.execute(
                    """
                    SELECT materia, MAX(data) AS ultima_data
                    FROM sessoes
                    WHERE concluida = 1
                    GROUP BY materia
                    """
                ).fetchall()
            }
            questoes_map = {
                row["materia"]: (int(row["total_feitas"]), int(row["acertos"]))
                for row in conn.execute(
                    """
                    SELECT materia, SUM(total_feitas) AS total_feitas, SUM(acertos) AS acertos
                    FROM questoes
                    GROUP BY materia
                    """
                ).fetchall()
            }

    peso_labels = {3: "Alto", 2: "Médio", 1: "Complementar"}
    recomendacoes: list[dict[str, Any]] = []

    for materia in MATERIAS_PCSP:
        peso = PESO_EDITAL_PCSP.get(materia, 2)
        minutos_7d = sessoes_7d.get(materia, 0)
        ult_str = ultima_sessao.get(materia)
        dias_sem_estudo = (ref - date.fromisoformat(ult_str)).days if ult_str else None

        total_q, acertos_q = questoes_map.get(materia, (0, 0))
        taxa_acerto = round((acertos_q / total_q) * 100.0, 1) if total_q > 0 else None

        if taxa_acerto is None:
            comp_questoes = 25.0
        else:
            comp_questoes = max(0.0, (85.0 - taxa_acerto) / 85.0) * 50.0
            if taxa_acerto < 65.0:
                comp_questoes = min(55.0, comp_questoes + 15.0)

        if minutos_7d == 0:
            comp_negligencia = 30.0
        elif minutos_7d < 50:
            comp_negligencia = 18.0
        elif minutos_7d < 100:
            comp_negligencia = 10.0
        else:
            comp_negligencia = 0.0

        comp_peso = float(peso * 5)
        score = round(min(100.0, comp_questoes + comp_negligencia + comp_peso), 1)

        if score >= 65.0:
            nivel = "🔴 Foco Máximo"
        elif score >= 30.0:
            nivel = "🟠 Atenção"
        else:
            nivel = "🟢 Manutenção"

        if taxa_acerto is not None and taxa_acerto < 65.0 and minutos_7d == 0:
            motivo = (
                f"Acerto crítico ({taxa_acerto:.1f}%) e 0 min nos últimos 7 dias — "
                "faça 1 bloco de 50 min de revisão + 20 questões hoje."
            )
        elif taxa_acerto is not None and taxa_acerto < 65.0:
            motivo = (
                f"Acerto abaixo do corte ({taxa_acerto:.1f}%) — "
                "revise os erros recentes e resolva um bloco focado de questões."
            )
        elif taxa_acerto is None and minutos_7d == 0:
            motivo = (
                f"Sem estudo nos últimos 7 dias e sem questões lançadas (peso {peso_labels[peso]} no edital) — "
                "faça 1 bloco + 15 questões diagnósticas."
            )
        elif minutos_7d == 0:
            motivo = (
                f"Risco de esquecimento: 0 min nos últimos 7 dias (acerto {taxa_acerto:.1f}%) — "
                "encaixe ao menos um Modo Resgate de 20 min."
            )
        elif taxa_acerto is None:
            motivo = (
                f"{minutos_7d} min estudados na semana, mas sem questões registradas — "
                "faça 20 questões para medir sua retenção real."
            )
        elif taxa_acerto < 80.0:
            motivo = (
                f"Acerto em {taxa_acerto:.1f}% (alvo PC-SP: 80%+) — "
                "reforce questões da banca Vunesp nos tópicos mais errados."
            )
        else:
            motivo = (
                f"Desempenho sólido ({taxa_acerto:.1f}% e {minutos_7d} min/sem) — "
                "mantenha com revisões rápidas e baterias curtas."
            )

        recomendacoes.append(
            {
                "materia": materia,
                "peso_edital": peso,
                "peso_label": peso_labels[peso],
                "minutos_7d": minutos_7d,
                "dias_sem_estudo": dias_sem_estudo,
                "total_questoes": total_q,
                "taxa_acerto": taxa_acerto,
                "score_prioridade": score,
                "nivel": nivel,
                "motivo_recomendacao": motivo,
            }
        )

    recomendacoes.sort(
        key=lambda r: (
            -r["score_prioridade"],
            -r["peso_edital"],
            r["minutos_7d"],
            r["materia"],
        )
    )
    return recomendacoes


def obter_gamificacao(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Calcula XP, Moedas Táticas, Patente PC-SP, Medalhas, Escudos e humor do mascote."""
    ref = hoje or date.today()
    hoje_iso = ref.isoformat()
    ontem_iso = (ref - timedelta(days=1)).isoformat()
    anteontem_iso = (ref - timedelta(days=2)).isoformat()

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)

    if cloud is not None:
        sessoes_rows = [
            {
                "data": str(r["data"])[:10],
                "duracao_minutos": int(r["duracao_minutos"]),
                "tipo_sessao": r["tipo_sessao"],
            }
            for r in (
                sb.rest_request(
                    cloud,
                    "GET",
                    "sessoes",
                    params=[
                        ("select", "data,duracao_minutos,tipo_sessao"),
                        ("concluida", "eq.true"),
                    ],
                )
                or []
            )
        ]
        questoes_rows = [
            {
                "data": str(r["data"])[:10],
                "materia": r["materia"],
                "total_feitas": int(r["total_feitas"]),
                "acertos": int(r["acertos"]),
            }
            for r in (
                sb.rest_request(
                    cloud,
                    "GET",
                    "questoes",
                    params=[("select", "data,materia,total_feitas,acertos")],
                )
                or []
            )
        ]
        falhas_rows = sb.rest_request(cloud, "GET", "motivos_falha", params=[("select", "id")])
        total_falhas = len(falhas_rows or [])
        revisoes_rows = sb.rest_request(
            cloud,
            "GET",
            "revisoes",
            params=[("select", "data_revisao,concluida")],
        ) or []
    else:
        with _connect(db_path) as conn:
            sessoes_rows = [
                dict(r)
                for r in conn.execute(
                    """
                    SELECT data, duracao_minutos, tipo_sessao
                    FROM sessoes
                    WHERE concluida = 1
                    """
                ).fetchall()
            ]
            questoes_rows = [
                dict(r)
                for r in conn.execute(
                    """
                    SELECT data, materia, total_feitas, acertos
                    FROM questoes
                    """
                ).fetchall()
            ]
            total_falhas = int(
                conn.execute("SELECT COUNT(*) AS c FROM motivos_falha").fetchone()["c"]
            )
            has_rev = conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='revisoes'"
            ).fetchone()
            revisoes_rows = (
                [
                    dict(r)
                    for r in conn.execute("SELECT data_revisao, concluida FROM revisoes").fetchall()
                ]
                if has_rev
                else []
            )

    minutos_normal = sum(
        int(r["duracao_minutos"]) for r in sessoes_rows if r["tipo_sessao"] == "Normal"
    )
    minutos_resgate = sum(
        int(r["duracao_minutos"]) for r in sessoes_rows if r["tipo_sessao"] == "Modo Resgate"
    )
    total_sessoes = len(sessoes_rows)
    usou_resgate = any(r["tipo_sessao"] == "Modo Resgate" for r in sessoes_rows)

    minutos_por_dia: dict[str, int] = {}
    for r in sessoes_rows:
        minutos_por_dia[r["data"]] = minutos_por_dia.get(r["data"], 0) + int(r["duracao_minutos"])
    minutos_hoje = minutos_por_dia.get(hoje_iso, 0)
    bateu_meta_algum_dia = any(m >= META_DIARIA_MINUTOS for m in minutos_por_dia.values())

    total_questoes = sum(int(r["total_feitas"]) for r in questoes_rows)
    total_acertos = sum(int(r["acertos"]) for r in questoes_rows)
    questoes_hoje = sum(int(r["total_feitas"]) for r in questoes_rows if r["data"] == hoje_iso)

    revisoes_concluidas = sum(1 for r in revisoes_rows if bool(r["concluida"]))
    revisoes_hoje_pendentes = sum(
        1
        for r in revisoes_rows
        if (not bool(r["concluida"])) and str(r["data_revisao"])[:10] <= hoje_iso
    )

    dias_estudo = set(minutos_por_dia.keys())
    dias_escudo = set(perfil["escudos_usados_datas"])
    dias_validos = dias_estudo | dias_escudo
    streak = _calcular_streak_de_dias(dias_estudo, ref, dias_protegidos=dias_escudo)

    # Detecta se ontem ficou descoberto mas anteontem tinha ofensiva ativa (elegível para Escudo!)
    pode_salvar_ontem = (
        perfil["escudos_ofensiva"] > 0
        and (ontem_iso not in dias_validos)
        and (anteontem_iso in dias_validos)
    )

    # Fórmula de XP e Moedas Táticas
    xp_sessoes = int(round(minutos_normal * 2 + minutos_resgate * 1.5))
    xp_questoes = total_questoes * 2 + total_acertos * 3
    xp_streak = streak * 25
    xp_revisoes = revisoes_concluidas * 25
    xp_total = xp_sessoes + xp_questoes + xp_streak + xp_revisoes

    moedas_ganhas = (xp_total // 5) + (revisoes_concluidas * 15)
    moedas_saldo = max(0, moedas_ganhas - int(perfil["moedas_gastas"]))

    # Determinar patente atual e próxima patente
    patente_atual = PATENTES_PCSP[0]
    proxima_patente = PATENTES_PCSP[1]
    for idx, pat in enumerate(PATENTES_PCSP):
        if xp_total >= pat[1]:
            patente_atual = pat
            proxima_patente = PATENTES_PCSP[idx + 1] if idx + 1 < len(PATENTES_PCSP) else None

    nivel, xp_base, nome_patente, icone_patente = patente_atual
    if proxima_patente is not None:
        xp_proximo = proxima_patente[1]
        nome_proxima = proxima_patente[2]
        faixa = max(1, xp_proximo - xp_base)
        progresso_nivel = min(1.0, max(0.0, (xp_total - xp_base) / faixa))
        xp_faltante = max(0, xp_proximo - xp_total)
    else:
        xp_proximo = xp_total
        nome_proxima = "Patente Máxima!"
        progresso_nivel = 1.0
        xp_faltante = 0

    desempenho = _agregar_desempenho_questoes(questoes_rows)
    sniper_80 = any(d["total_feitas"] >= 20 and d["taxa_acerto"] >= 80.0 for d in desempenho)

    medalhas = [
        {
            "id": "primeiro_passo",
            "icone": "🐣",
            "titulo": "Primeiro Passo",
            "descricao": "Concluir a 1ª sessão de estudo",
            "desbloqueada": total_sessoes >= 1,
        },
        {
            "id": "resgate",
            "icone": "🛡️",
            "titulo": "Guardião do Resgate",
            "descricao": "Usar o Modo Resgate para não zerar",
            "desbloqueada": usou_resgate,
        },
        {
            "id": "streak_3",
            "icone": "🔥",
            "titulo": "Chama Acesa",
            "descricao": "Manter 3 dias seguidos de ofensiva",
            "desbloqueada": streak >= 3,
        },
        {
            "id": "streak_7",
            "icone": "⚡",
            "titulo": "Imparável",
            "descricao": "Manter 7 dias seguidos de ofensiva",
            "desbloqueada": streak >= 7,
        },
        {
            "id": "meta_240",
            "icone": "👑",
            "titulo": "Dia de Aprovação",
            "descricao": "Bater 240 min concluídos em um dia",
            "desbloqueada": bateu_meta_algum_dia,
        },
        {
            "id": "sniper_80",
            "icone": "🎯",
            "titulo": "Sniper Vunesp",
            "descricao": "80%+ de acerto (mín. 20 questões)",
            "desbloqueada": sniper_80,
        },
        {
            "id": "centuriao",
            "icone": "📚",
            "titulo": "Centurião",
            "descricao": "Resolver 100+ questões no total",
            "desbloqueada": total_questoes >= 100,
        },
        {
            "id": "autoconhecimento",
            "icone": "🧠",
            "titulo": "Mente Blindada",
            "descricao": "Registrar uma falha com honestidade",
            "desbloqueada": total_falhas >= 1,
        },
    ]

    missoes_diarias = [
        {
            "id": "sessao_hoje",
            "titulo": "Quebrar a Inércia",
            "meta_txt": "Concluir 1 sessão hoje (Normal ou Resgate)",
            "progresso": 1.0 if minutos_hoje > 0 else 0.0,
            "concluida": minutos_hoje > 0,
            "recompensa": "+30 a +100 XP",
        },
        {
            "id": "questoes_hoje",
            "titulo": "Bateria Vunesp",
            "meta_txt": f"Resolver 20 questões hoje ({min(questoes_hoje, 20)}/20)",
            "progresso": min(1.0, questoes_hoje / 20.0),
            "concluida": questoes_hoje >= 20,
            "recompensa": "+100 XP potencial",
        },
        {
            "id": "meta_hoje",
            "titulo": "Meta Titular (4h)",
            "meta_txt": f"Atingir {META_DIARIA_MINUTOS} min hoje ({min(minutos_hoje, META_DIARIA_MINUTOS)}/{META_DIARIA_MINUTOS})",
            "progresso": min(1.0, minutos_hoje / float(META_DIARIA_MINUTOS)),
            "concluida": minutos_hoje >= META_DIARIA_MINUTOS,
            "recompensa": "+480 XP",
        },
    ]

    # Humor e fala do mascote (Inspetor Caramelo)
    if minutos_hoje >= META_DIARIA_MINUTOS:
        humor_mascote = "feliz"
        fala_mascote = (
            f"Aí sim, {nome_patente}! {minutos_hoje} min fechados hoje — padrão de aprovação na PC-SP! "
            "Sua ofensiva está blindada e o distintivo cada vez mais perto!"
        )
    elif minutos_hoje > 0:
        faltam = META_DIARIA_MINUTOS - minutos_hoje
        humor_mascote = "foco"
        fala_mascote = (
            f"Boa, {nome_patente}! Já garantimos {minutos_hoje} min hoje e a ofensiva tá viva. "
            f"Faltam {faltam} min pra fechar a meta titular — bora mais um bloco na lupa!"
        )
    elif streak > 0:
        humor_mascote = "alerta"
        fala_mascote = (
            f"Ôpa! Você tem {streak} dia(s) de ofensiva e ainda está ZERADO hoje! "
            "Não me obrigue a abrir um inquérito — faz um Modo Resgate de 20 min agora!"
        )
    else:
        humor_mascote = "alerta"
        fala_mascote = (
            "Ei, futuro policial! A procrastinação tá tentando te distrair de novo. "
            "Quebra a inércia AGORA com 20 minutinhos no Modo Resgate que eu te dou +30 XP!"
        )

    if revisoes_hoje_pendentes > 0 and humor_mascote != "feliz":
        fala_mascote += f" (PS: você tem {revisoes_hoje_pendentes} revisão(ões) espaçada(s) esperando hoje!)"

    return {
        "xp_total": xp_total,
        "moedas_ganhas": moedas_ganhas,
        "moedas_saldo": moedas_saldo,
        "escudos_ofensiva": int(perfil["escudos_ofensiva"]),
        "itens_comprados": list(perfil["itens_comprados"]),
        "itens_equipados": list(perfil["itens_equipados"]),
        "pode_salvar_ontem": pode_salvar_ontem,
        "revisoes_concluidas": revisoes_concluidas,
        "revisoes_hoje_pendentes": revisoes_hoje_pendentes,
        "nivel": nivel,
        "patente": nome_patente,
        "icone_patente": icone_patente,
        "proxima_patente": nome_proxima,
        "xp_proximo": xp_proximo,
        "xp_faltante": xp_faltante,
        "progresso_nivel": progresso_nivel,
        "streak": streak,
        "minutos_hoje": minutos_hoje,
        "questoes_hoje": questoes_hoje,
        "medalhas": medalhas,
        "medalhas_desbloqueadas": sum(1 for m in medalhas if m["desbloqueada"]),
        "total_medalhas": len(medalhas),
        "missoes_diarias": missoes_diarias,
        "humor_mascote": humor_mascote,
        "fala_mascote": fala_mascote,
    }


def limpar_todos_dados(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, int]:
    """Remove todos os registros de estudos, revisões, erros e perfil gamificado."""
    if cloud is not None:
        removidos: dict[str, int] = {}
        for tabela in ("sessoes", "questoes", "motivos_falha", "revisoes", "caderno_erros"):
            apagados = sb.rest_request(
                cloud,
                "DELETE",
                tabela,
                params=[("id", "gt.0")],
                prefer="return=representation",
            )
            removidos[tabela] = len(apagados or [])
        sb.rest_request(
            cloud,
            "DELETE",
            "perfil_jogador",
            params=[("moedas_gastas", "gte.0")],
            prefer="return=representation",
        )
        return removidos

    with _connect(db_path) as conn:
        removidos = {
            "sessoes": conn.execute("DELETE FROM sessoes").rowcount,
            "questoes": conn.execute("DELETE FROM questoes").rowcount,
            "motivos_falha": conn.execute("DELETE FROM motivos_falha").rowcount,
        }
        for tabela_extra in ("revisoes", "caderno_erros"):
            has_t = conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name=?",
                (tabela_extra,),
            ).fetchone()
            if has_t:
                removidos[tabela_extra] = conn.execute(f"DELETE FROM {tabela_extra}").rowcount
        has_perf = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='perfil_jogador'"
        ).fetchone()
        if has_perf:
            conn.execute("DELETE FROM perfil_jogador")
        has_seq = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='sqlite_sequence'"
        ).fetchone()
        if has_seq:
            conn.execute(
                "DELETE FROM sqlite_sequence WHERE name IN "
                "('sessoes', 'questoes', 'motivos_falha', 'revisoes', 'caderno_erros')"
            )
    return removidos
