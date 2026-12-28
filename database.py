"""Camada de persistência (SQLite local ou Supabase na nuvem) e métricas para PC-SP."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path
import sqlite3
from typing import Any

import supabase_client as sb

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "estudos.db"

META_DIARIA_MINUTOS = 240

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

            CREATE INDEX IF NOT EXISTS idx_sessoes_data ON sessoes(data);
            CREATE INDEX IF NOT EXISTS idx_questoes_materia ON questoes(materia);
            CREATE INDEX IF NOT EXISTS idx_falhas_data ON motivos_falha(data);
            """
        )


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


def _calcular_streak_de_dias(dias_com_estudo: set[str], ref: date) -> int:
    if not dias_com_estudo:
        return 0
    if ref.isoformat() in dias_com_estudo:
        cursor = ref
    elif (ref - timedelta(days=1)).isoformat() in dias_com_estudo:
        cursor = ref - timedelta(days=1)
    else:
        return 0

    streak = 0
    while cursor.isoformat() in dias_com_estudo:
        streak += 1
        cursor -= timedelta(days=1)
    return streak


def calcular_streak(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Calcula a ofensiva (Streak) pela Regra 1 (Zero Dias Zerados).

    Qualquer sessão concluída no dia (Normal ou Modo Resgate) protege o streak.
    Se hoje ainda não houver sessão concluída, mas ontem houve, o streak permanece
    ativo até o fim do dia para incentivar a manutenção da corrente.
    """
    ref = hoje or date.today()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "sessoes",
            params=[("select", "data"), ("concluida", "eq.true")],
        )
        dias_com_estudo = {str(r["data"])[:10] for r in (rows or [])}
        return _calcular_streak_de_dias(dias_com_estudo, ref)

    with _connect(db_path) as conn:
        rows = conn.execute(
            """
            SELECT DISTINCT data
            FROM sessoes
            WHERE concluida = 1
            """
        ).fetchall()

    dias_com_estudo = {row["data"] for row in rows}
    return _calcular_streak_de_dias(dias_com_estudo, ref)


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
    """Calcula índice de prioridade (0-100) e recomendação prática por matéria da PC-SP.

    Combina três fatores:
      1. Desempenho em questões (déficit frente ao alvo de 85% + alerta abaixo de 65%)
      2. Negligência nos últimos 7 dias (minutos concluídos e tempo sem estudo)
      3. Peso estratégico no edital PC-SP (Investigador / Escrivão)
    """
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

        # 1. Déficit em questões (0 a 55 pts)
        if taxa_acerto is None:
            comp_questoes = 25.0
        else:
            comp_questoes = max(0.0, (85.0 - taxa_acerto) / 85.0) * 50.0
            if taxa_acerto < 65.0:
                comp_questoes = min(55.0, comp_questoes + 15.0)

        # 2. Negligência nos últimos 7 dias (0 a 30 pts)
        if minutos_7d == 0:
            comp_negligencia = 30.0
        elif minutos_7d < 50:
            comp_negligencia = 18.0
        elif minutos_7d < 100:
            comp_negligencia = 10.0
        else:
            comp_negligencia = 0.0

        # 3. Peso no edital PC-SP (5 a 15 pts)
        comp_peso = float(peso * 5)

        score = round(min(100.0, comp_questoes + comp_negligencia + comp_peso), 1)

        if score >= 65.0:
            nivel = "🔴 Foco Máximo"
        elif score >= 30.0:
            nivel = "🟠 Atenção"
        else:
            nivel = "🟢 Manutenção"

        # Ação prática personalizada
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
    """Calcula XP, Patente PC-SP, Medalhas, Missões Diárias e humor do mascote."""
    ref = hoje or date.today()
    hoje_iso = ref.isoformat()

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
        falhas_rows = sb.rest_request(
            cloud,
            "GET",
            "motivos_falha",
            params=[("select", "id")],
        )
        total_falhas = len(falhas_rows or [])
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

    streak = _calcular_streak_de_dias(set(minutos_por_dia.keys()), ref)

    # Fórmula de XP
    xp_sessoes = int(round(minutos_normal * 2 + minutos_resgate * 1.5))
    xp_questoes = total_questoes * 2 + total_acertos * 3
    xp_streak = streak * 25
    xp_total = xp_sessoes + xp_questoes + xp_streak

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

    # Verificar Sniper Vunesp (>=80% com >=20 questões em alguma matéria)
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

    return {
        "xp_total": xp_total,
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
    """Remove todos os registros das tabelas sessoes, questoes e motivos_falha."""
    if cloud is not None:
        removidos: dict[str, int] = {}
        for tabela in ("sessoes", "questoes", "motivos_falha"):
            apagados = sb.rest_request(
                cloud,
                "DELETE",
                tabela,
                params=[("id", "gt.0")],
                prefer="return=representation",
            )
            removidos[tabela] = len(apagados or [])
        return removidos

    with _connect(db_path) as conn:
        removidos = {
            "sessoes": conn.execute("DELETE FROM sessoes").rowcount,
            "questoes": conn.execute("DELETE FROM questoes").rowcount,
            "motivos_falha": conn.execute("DELETE FROM motivos_falha").rowcount,
        }
        has_seq = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='sqlite_sequence'"
        ).fetchone()
        if has_seq:
            conn.execute(
                "DELETE FROM sqlite_sequence WHERE name IN ('sessoes', 'questoes', 'motivos_falha')"
            )
    return removidos
