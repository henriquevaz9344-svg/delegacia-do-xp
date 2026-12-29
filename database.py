"""Camada de persistência (SQLite local ou Supabase na nuvem) e métricas para PC-SP."""

from __future__ import annotations

from datetime import date, timedelta
import csv
import io
import json
from pathlib import Path
import sqlite3
from typing import Any

import sala_de_aula as sala
import supabase_client as sb
import trilhas_pcsp as tr

BASE_DIR = Path(__file__).resolve().parent
DB_PATH = BASE_DIR / "estudos.db"

META_DIARIA_MINUTOS = 240
MAX_ESCUDOS_OFENSIVA = 3
HP_CHEFE_SEMANAL = 1000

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

# Edital Verticalizado PC-SP (Investigador & Escrivão — principais tópicos Vunesp)
EDITAL_PCSP_TOPICOS: dict[str, tuple[tuple[str, str], ...]] = {
    "Língua Portuguesa": (
        ("lp_interpretacao", "Leitura, Interpretação de Texto e Sentido Próprio/Figurado"),
        ("lp_classes", "Classes de Palavras (Emprego de Pronomes, Verbos e Conjunções)"),
        ("lp_concordancia", "Concordância Verbal e Nominal"),
        ("lp_regencia_crase", "Regência Verbal/Nominal e Crase"),
        ("lp_pontuacao", "Pontuação e Reescrita de Frases (Coesão e Coerência)"),
        ("lp_colocacao", "Colocação Pronominal e Vozes Verbais"),
    ),
    "Direito Penal": (
        ("dp_aplicacao", "Aplicação da Lei Penal (Tempo, Lugar e Extraterritorialidade)"),
        ("dp_fato_tipico", "Teoria do Crime (Fato Típico, Ilicitude e Culpabilidade)"),
        ("dp_concurso", "Concurso de Pessoas e Concurso de Crimes"),
        ("dp_vida", "Crimes contra a Pessoa e contra a Vida"),
        ("dp_patrimonio", "Crimes contra o Patrimônio (Furto, Roubo, Estelionato, Receptação)"),
        ("dp_adm_publica", "Crimes contra a Administração Pública (Peculato, Corrupção, Prevaricação)"),
    ),
    "Direito Processual Penal": (
        ("dpp_inquerito", "Inquérito Policial (Características, Prazos, Indiciamento e Arquivamento)"),
        ("dpp_acao_penal", "Ação Penal Pública e Privada"),
        ("dpp_provas", "Provas, Cadeia de Custódia, Busca e Apreensão"),
        ("dpp_prisoes", "Prisão em Flagrante, Preventiva, Temporária e Medidas Cautelares"),
        ("dpp_sujeitos", "Jurisdição, Competência e Sujeitos do Processo"),
        ("dpp_nulidades", "Citações, Intimações, Nulidades e Recursos"),
    ),
    "Legislação Especial": (
        ("le_drogas", "Lei de Drogas (Lei nº 11.343/2006)"),
        ("le_hediondos", "Crimes Hediondos (Lei nº 8.072/1990)"),
        ("le_maria_penha", "Lei Maria da Penha (Lei nº 11.340/2006)"),
        ("le_abuso", "Lei de Abuso de Autoridade (Lei nº 13.869/2019)"),
        ("le_desarmamento", "Estatuto do Desarmamento (Lei nº 10.826/2003)"),
        ("le_orcrim", "Organizações Criminosas (Lei nº 12.850/2013) e Interceptação Telefônica"),
        ("le_lc207", "Lei Orgânica da Polícia Civil de SP (LC nº 207/1979)"),
    ),
    "Direito Constitucional": (
        ("dc_fundamentos", "Princípios Fundamentais (Arts. 1º ao 4º da CF/88)"),
        ("dc_direitos_ind", "Direitos e Garantias Fundamentais e Remédios Constitucionais (Art. 5º)"),
        ("dc_nacionalidade", "Direitos Sociais, Nacionalidade e Direitos Políticos"),
        ("dc_adm_pub", "Administração Pública e Servidores (Arts. 37 ao 41)"),
        ("dc_seg_publica", "Defesa do Estado e Segurança Pública (Art. 144 da CF/88)"),
    ),
    "Direito Administrativo": (
        ("da_principios", "Princípios Expressos e Implícitos da Administração Pública"),
        ("da_poderes", "Poderes Administrativos (Especialmente Poder de Polícia)"),
        ("da_atos", "Atos Administrativos (Elementos, Atributos e Extinção)"),
        ("da_resp_civil", "Responsabilidade Civil do Estado"),
        ("da_improbidade", "Lei de Improbidade Administrativa (Lei nº 8.429/1992 atualizada)"),
    ),
    "Direitos Humanos": (
        ("dh_teoria", "Teoria Geral, Gerações e Características dos Direitos Humanos"),
        ("dh_dudh", "Declaração Universal dos Direitos Humanos (DUDH — 1948)"),
        ("dh_pacto_sj", "Pacto de San José da Costa Rica (Convenção Americana)"),
        ("dh_seguranca", "Direitos Humanos e Atuação Policial (Uso Progressivo da Força)"),
    ),
    "Criminologia": (
        ("crim_conceito", "Conceito, Objeto, Método e Funções da Criminologia"),
        ("crim_escolas", "Escolas Sociológicas e Teorias Criminológicas (Consenso e Conflito)"),
        ("crim_vitima", "Vitimologia (Vitimização Primária, Secundária e Terciária)"),
        ("crim_prevencao", "Prevenção da Infração Penal e Modelos de Reação ao Crime"),
    ),
    "Informática": (
        ("inf_so", "Sistemas Operacionais (Windows 10/11 e Linux: Pastas, Atalhos e Permissões)"),
        ("inf_office", "Editores de Texto e Planilhas (Word, Excel: Fórmulas e Atalhos Vunesp)"),
        ("inf_redes", "Redes de Computadores, Internet, Intranet, Protocolos e Navegadores"),
        ("inf_seguranca", "Segurança da Informação (Malwares, Phishing, Criptografia, Backup e Firewall)"),
        ("inf_nuvem", "Computação em Nuvem, E-mail e Conceitos de Crimes Cibernéticos"),
    ),
    "Raciocínio Lógico (RLM)": (
        ("rlm_proposicoes", "Estruturas Lógicas, Conectivos e Tabela-Verdade"),
        ("rlm_equivalencias", "Equivalências Lógicas e Negações de Proposições (Leis de De Morgan)"),
        ("rlm_diagramas", "Diagramas Lógicos (Todo, Algum, Nenhum) e Argumentação"),
        ("rlm_sequencias", "Sequências Lógicas, Padrões Numéricos e Associação Lógica"),
        ("rlm_conjuntos", "Conjuntos, Porcentagem, Razão/Proporção e Probabilidade Básica"),
    ),
    "Atualidades": (
        ("atu_seguranca", "Segurança Pública, Tecnologia Policial e Políticas Criminais no Brasil/SP"),
        ("atu_brasil", "Política, Economia e Sociedade Brasileira (Últimos 12 meses)"),
        ("atu_mundo", "Geopolítica Internacional, Meio Ambiente e Inteligência Artificial"),
    ),
}

TODOS_TOPICOS_EDITAL: dict[str, tuple[str, str]] = {
    tid: (materia, titulo)
    for materia, lista in EDITAL_PCSP_TOPICOS.items()
    for tid, titulo in lista
}

CHEFES_SEMANAIS: tuple[dict[str, str], ...] = (
    {
        "nome": "Barão da Pegadinha Vunesp",
        "icone": "👾",
        "frase": "Quero ver acertar a exceção da exceção sem cair na letra A!",
    },
    {
        "nome": "Dragão da Procrastinação",
        "icone": "🐉",
        "frase": "Só mais 5 minutinhos no celular... ninguém vai notar!",
    },
    {
        "nome": "Robô do Raciocínio Lógico",
        "icone": "🤖",
        "frase": "Negue 'Se estudo, então passo' sem tremer na base!",
    },
    {
        "nome": "Escorpião do Código Penal",
        "icone": "🦂",
        "frase": "Furto qualificado ou roubo impróprio? Decide rápido!",
    },
)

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
                escudos_usados_datas TEXT NOT NULL DEFAULT '[]',
                edital_concluidos TEXT NOT NULL DEFAULT '[]',
                meta_semana_min INTEGER NOT NULL DEFAULT 240,
                meta_fim_semana_min INTEGER NOT NULL DEFAULT 240,
                data_prova TEXT DEFAULT NULL,
                trilhas_concluidas TEXT NOT NULL DEFAULT '[]',
                aulas_concluidas TEXT NOT NULL DEFAULT '[]'
            );

            CREATE TABLE IF NOT EXISTS fila_revisao_questoes (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                qid TEXT NOT NULL UNIQUE,
                fonte TEXT NOT NULL DEFAULT 'arena',
                materia TEXT NOT NULL,
                enunciado TEXT NOT NULL,
                opcoes_json TEXT NOT NULL,
                correta TEXT NOT NULL,
                explicacao TEXT NOT NULL DEFAULT '',
                etapa_dias INTEGER NOT NULL DEFAULT 1,
                acertos_seguidos INTEGER NOT NULL DEFAULT 0,
                proxima_revisao TEXT NOT NULL,
                criado_em TEXT NOT NULL,
                ultima_revisao TEXT DEFAULT NULL
            );

            CREATE TABLE IF NOT EXISTS anotacoes_aulas (
                aula_id TEXT PRIMARY KEY,
                texto TEXT NOT NULL DEFAULT '',
                atualizado_em TEXT NOT NULL
            );

            CREATE INDEX IF NOT EXISTS idx_sessoes_data ON sessoes(data);
            CREATE INDEX IF NOT EXISTS idx_questoes_materia ON questoes(materia);
            CREATE INDEX IF NOT EXISTS idx_falhas_data ON motivos_falha(data);
            CREATE INDEX IF NOT EXISTS idx_revisoes_data ON revisoes(data_revisao);
            CREATE INDEX IF NOT EXISTS idx_erros_materia ON caderno_erros(materia);
            CREATE INDEX IF NOT EXISTS idx_fila_rev_prox ON fila_revisao_questoes(proxima_revisao);
            """
        )
        # Migração segura de bancos SQLite antigos
        cols = {
            r["name"]
            for r in conn.execute("PRAGMA table_info(perfil_jogador)").fetchall()
        }
        if "edital_concluidos" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN edital_concluidos TEXT NOT NULL DEFAULT '[]'"
            )
        if "meta_semana_min" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN meta_semana_min INTEGER NOT NULL DEFAULT 240"
            )
        if "meta_fim_semana_min" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN meta_fim_semana_min INTEGER NOT NULL DEFAULT 240"
            )
        if "data_prova" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN data_prova TEXT DEFAULT NULL"
            )


# =============================================================================
# LEITURAS CANÔNICAS (MAXIMIZA CACHE HIT DO MODO TURBO NO SUPABASE)
# =============================================================================


def _cloud_todas_sessoes_concluidas(cloud: dict[str, Any]) -> list[dict[str, Any]]:
    rows = sb.rest_request(
        cloud,
        "GET",
        "sessoes",
        params=[
            ("select", "id,data,materia,duracao_minutos,tipo_sessao,concluida"),
            ("concluida", "eq.true"),
            ("order", "data.desc,id.desc"),
        ],
    )
    return [
        {
            "id": int(r["id"]),
            "data": str(r["data"])[:10],
            "materia": r["materia"],
            "duracao_minutos": int(r["duracao_minutos"]),
            "tipo_sessao": r["tipo_sessao"],
            "concluida": 1,
        }
        for r in (rows or [])
    ]


def _cloud_todas_questoes(cloud: dict[str, Any]) -> list[dict[str, Any]]:
    rows = sb.rest_request(
        cloud,
        "GET",
        "questoes",
        params=[
            ("select", "id,data,materia,total_feitas,acertos"),
            ("order", "data.desc,id.desc"),
        ],
    )
    return [
        {
            "id": int(r["id"]),
            "data": str(r["data"])[:10],
            "materia": r["materia"],
            "total_feitas": int(r["total_feitas"]),
            "acertos": int(r["acertos"]),
        }
        for r in (rows or [])
    ]


def _cloud_todas_revisoes(cloud: dict[str, Any]) -> list[dict[str, Any]]:
    rows = sb.rest_request(
        cloud,
        "GET",
        "revisoes",
        params=[
            ("select", "id,materia,topico,data_origem,data_revisao,etapa,concluida"),
            ("order", "data_revisao.asc,id.asc"),
        ],
    )
    return [
        {
            "id": int(r["id"]),
            "materia": r["materia"],
            "topico": r.get("topico") or "",
            "data_origem": str(r["data_origem"])[:10],
            "data_revisao": str(r["data_revisao"])[:10],
            "etapa": r["etapa"],
            "concluida": bool(r["concluida"]),
        }
        for r in (rows or [])
    ]


def _cloud_todas_falhas(cloud: dict[str, Any]) -> list[dict[str, Any]]:
    rows = sb.rest_request(
        cloud,
        "GET",
        "motivos_falha",
        params=[
            ("select", "id,data,motivo,observacao"),
            ("order", "data.desc,id.desc"),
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
        raw_rows = _cloud_todas_revisoes(cloud)
        if apenas_pendentes:
            raw_rows = [r for r in raw_rows if not r["concluida"]]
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
        raw_rows = sb.rest_request(
            cloud,
            "GET",
            "caderno_erros",
            params=[
                ("select", "id,data,materia,topico,erro_pegadinha,correcao,revisado"),
                ("order", "revisado.asc,data.desc,id.desc"),
            ],
        ) or []
        if materia and materia != "Todas":
            raw_rows = [r for r in raw_rows if r["materia"] == materia]
        if apenas_nao_revisados:
            raw_rows = [r for r in raw_rows if not bool(r["revisado"])]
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
        if not str(r.get("topico") or "").startswith(("REV_Q|", "NOTA_AULA|"))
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
# PERFIL GAMIFICADO, EDITAL VERTICALIZADO, LOJA 3D E ESCUDOS DE OFENSIVA
# =============================================================================


def _perfil_padrao() -> dict[str, Any]:
    return {
        "moedas_gastas": 0,
        "escudos_ofensiva": 0,
        "itens_comprados": [],
        "itens_equipados": [],
        "escudos_usados_datas": [],
        "edital_concluidos": [],
        "trilhas_concluidas": [],
        "aulas_concluidas": [],
        "meta_semana_min": META_DIARIA_MINUTOS,
        "meta_fim_semana_min": META_DIARIA_MINUTOS,
        "data_prova": None,
    }


def obter_perfil_jogador(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Carrega inventário da lojinha 3D, metas flexíveis, data da prova e tópicos do edital."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "perfil_jogador",
            params=[
                (
                    "select",
                    "moedas_gastas,escudos_ofensiva,itens_comprados,itens_equipados,"
                    "escudos_usados_datas,edital_concluidos,trilhas_concluidas,aulas_concluidas,"
                    "meta_semana_min,meta_fim_semana_min,data_prova",
                ),
                ("limit", "1"),
            ],
        )
        if not rows:
            return _perfil_padrao()
        row = rows[0]
        dp = row.get("data_prova")
        return {
            "moedas_gastas": int(row.get("moedas_gastas") or 0),
            "escudos_ofensiva": int(row.get("escudos_ofensiva") or 0),
            "itens_comprados": _parse_json_list(row.get("itens_comprados")),
            "itens_equipados": _parse_json_list(row.get("itens_equipados")),
            "escudos_usados_datas": _parse_json_list(row.get("escudos_usados_datas")),
            "edital_concluidos": _parse_json_list(row.get("edital_concluidos")),
            "trilhas_concluidas": _parse_json_list(row.get("trilhas_concluidas")),
            "aulas_concluidas": _parse_json_list(row.get("aulas_concluidas")),
            "meta_semana_min": int(row.get("meta_semana_min") or META_DIARIA_MINUTOS),
            "meta_fim_semana_min": int(row.get("meta_fim_semana_min") or META_DIARIA_MINUTOS),
            "data_prova": str(dp)[:10] if dp else None,
        }

    with _connect(db_path) as conn:
        has_tbl = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='perfil_jogador'"
        ).fetchone()
        if not has_tbl:
            return _perfil_padrao()
        cols = {
            r["name"]
            for r in conn.execute("PRAGMA table_info(perfil_jogador)").fetchall()
        }
        col_edital = "edital_concluidos" if "edital_concluidos" in cols else "'[]' AS edital_concluidos"
        col_trilha = "trilhas_concluidas" if "trilhas_concluidas" in cols else "'[]' AS trilhas_concluidas"
        col_aula = "aulas_concluidas" if "aulas_concluidas" in cols else "'[]' AS aulas_concluidas"
        col_ms = "meta_semana_min" if "meta_semana_min" in cols else f"{META_DIARIA_MINUTOS} AS meta_semana_min"
        col_mf = "meta_fim_semana_min" if "meta_fim_semana_min" in cols else f"{META_DIARIA_MINUTOS} AS meta_fim_semana_min"
        col_dp = "data_prova" if "data_prova" in cols else "NULL AS data_prova"
        row = conn.execute(
            f"""
            SELECT moedas_gastas, escudos_ofensiva, itens_comprados, itens_equipados,
                   escudos_usados_datas, {col_edital}, {col_trilha}, {col_aula}, {col_ms}, {col_mf}, {col_dp}
            FROM perfil_jogador
            WHERE id = 1
            """
        ).fetchone()
        if not row:
            return _perfil_padrao()
        dp = row["data_prova"]
        return {
            "moedas_gastas": int(row["moedas_gastas"]),
            "escudos_ofensiva": int(row["escudos_ofensiva"]),
            "itens_comprados": _parse_json_list(row["itens_comprados"]),
            "itens_equipados": _parse_json_list(row["itens_equipados"]),
            "escudos_usados_datas": _parse_json_list(row["escudos_usados_datas"]),
            "edital_concluidos": _parse_json_list(row["edital_concluidos"]),
            "trilhas_concluidas": _parse_json_list(row["trilhas_concluidas"]),
            "aulas_concluidas": _parse_json_list(row["aulas_concluidas"]),
            "meta_semana_min": int(row["meta_semana_min"] or META_DIARIA_MINUTOS),
            "meta_fim_semana_min": int(row["meta_fim_semana_min"] or META_DIARIA_MINUTOS),
            "data_prova": str(dp)[:10] if dp else None,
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
            "edital_concluidos": list(perfil.get("edital_concluidos", [])),
            "trilhas_concluidas": list(perfil.get("trilhas_concluidas", [])),
            "aulas_concluidas": list(perfil.get("aulas_concluidas", [])),
            "meta_semana_min": int(perfil.get("meta_semana_min") or META_DIARIA_MINUTOS),
            "meta_fim_semana_min": int(perfil.get("meta_fim_semana_min") or META_DIARIA_MINUTOS),
            "data_prova": perfil.get("data_prova"),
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
        cols = {
            r["name"]
            for r in conn.execute("PRAGMA table_info(perfil_jogador)").fetchall()
        }
        if "edital_concluidos" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN edital_concluidos TEXT NOT NULL DEFAULT '[]'"
            )
        if "meta_semana_min" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN meta_semana_min INTEGER NOT NULL DEFAULT 240"
            )
        if "meta_fim_semana_min" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN meta_fim_semana_min INTEGER NOT NULL DEFAULT 240"
            )
        if "data_prova" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN data_prova TEXT DEFAULT NULL"
            )
        if "trilhas_concluidas" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN trilhas_concluidas TEXT NOT NULL DEFAULT '[]'"
            )
        if "aulas_concluidas" not in cols:
            conn.execute(
                "ALTER TABLE perfil_jogador ADD COLUMN aulas_concluidas TEXT NOT NULL DEFAULT '[]'"
            )
        conn.execute(
            """
            INSERT INTO perfil_jogador (
                id, moedas_gastas, escudos_ofensiva, itens_comprados,
                itens_equipados, escudos_usados_datas, edital_concluidos,
                trilhas_concluidas, aulas_concluidas, meta_semana_min, meta_fim_semana_min, data_prova
            )
            VALUES (1, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            ON CONFLICT(id) DO UPDATE SET
                moedas_gastas = excluded.moedas_gastas,
                escudos_ofensiva = excluded.escudos_ofensiva,
                itens_comprados = excluded.itens_comprados,
                itens_equipados = excluded.itens_equipados,
                escudos_usados_datas = excluded.escudos_usados_datas,
                edital_concluidos = excluded.edital_concluidos,
                trilhas_concluidas = excluded.trilhas_concluidas,
                aulas_concluidas = excluded.aulas_concluidas,
                meta_semana_min = excluded.meta_semana_min,
                meta_fim_semana_min = excluded.meta_fim_semana_min,
                data_prova = excluded.data_prova
            """,
            (
                int(perfil["moedas_gastas"]),
                int(perfil["escudos_ofensiva"]),
                json.dumps(list(perfil["itens_comprados"])),
                json.dumps(list(perfil["itens_equipados"])),
                json.dumps(list(perfil["escudos_usados_datas"])),
                json.dumps(list(perfil.get("edital_concluidos", []))),
                json.dumps(list(perfil.get("trilhas_concluidas", []))),
                json.dumps(list(perfil.get("aulas_concluidas", []))),
                int(perfil.get("meta_semana_min") or META_DIARIA_MINUTOS),
                int(perfil.get("meta_fim_semana_min") or META_DIARIA_MINUTOS),
                perfil.get("data_prova"),
            ),
        )


def alternar_aula_sala(
    aula_id: str,
    concluida: bool | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[str]:
    """Marca ou desmarca uma aula da Sala de Aula como concluída."""
    validos = sala.todas_ids_aulas()
    if aula_id not in validos:
        raise ValueError(f"Aula desconhecida: {aula_id!r}.")

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    atual = set(perfil.get("aulas_concluidas", [])) & validos
    novo_estado = (aula_id not in atual) if concluida is None else bool(concluida)
    if novo_estado:
        atual.add(aula_id)
    else:
        atual.discard(aula_id)
    perfil["aulas_concluidas"] = sorted(atual)
    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    return perfil["aulas_concluidas"]


def obter_progresso_sala(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Retorna todas as aulas da Sala de Aula com progresso por matéria."""
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    return sala.calcular_resumo_sala(perfil.get("aulas_concluidas", []))


def alternar_tarefa_trilha(
    uid: str,
    concluida: bool | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Marca/desmarca tarefa da Trilha Estratégica e informa se uma trilha inteira foi fechada."""
    validos = tr.todos_uids_trilhas()
    if uid not in validos:
        raise ValueError(f"Tarefa de trilha desconhecida: {uid!r}.")

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    antes_resumo = tr.calcular_resumo_trilhas(perfil.get("trilhas_concluidas", []))
    atual = set(perfil.get("trilhas_concluidas", [])) & validos
    novo_estado = (uid not in atual) if concluida is None else bool(concluida)
    if novo_estado:
        atual.add(uid)
    else:
        atual.discard(uid)

    perfil["trilhas_concluidas"] = sorted(atual)
    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    depois_resumo = tr.calcular_resumo_trilhas(perfil["trilhas_concluidas"])

    return {
        "concluida": novo_estado,
        "fechou_nova_trilha": depois_resumo["trilhas_completas_qtd"] > antes_resumo["trilhas_completas_qtd"],
        "trilhas_completas_qtd": depois_resumo["trilhas_completas_qtd"],
        "resumo": depois_resumo,
    }


def obter_progresso_trilhas(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Retorna o cronograma completo das Trilhas 00-18 com progresso e prêmios."""
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    return tr.calcular_resumo_trilhas(perfil.get("trilhas_concluidas", []))


def obter_meta_para_data(dia: date, perfil: dict[str, Any] | None = None) -> int:
    """Retorna a meta diária em minutos conforme dia útil (seg-sex) ou fim de semana (sab-dom)."""
    p = perfil or _perfil_padrao()
    if dia.weekday() >= 5:
        return int(p.get("meta_fim_semana_min") or META_DIARIA_MINUTOS)
    return int(p.get("meta_semana_min") or META_DIARIA_MINUTOS)


def salvar_config_metas(
    meta_semana_min: int,
    meta_fim_semana_min: int,
    data_prova: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Salva metas flexíveis (dia útil / fim de semana) e data prevista da prova."""
    if not (20 <= int(meta_semana_min) <= 720):
        raise ValueError("A meta de dias úteis deve estar entre 20 e 720 minutos.")
    if not (20 <= int(meta_fim_semana_min) <= 720):
        raise ValueError("A meta de fim de semana deve estar entre 20 e 720 minutos.")

    dp_limpa: str | None = None
    if data_prova and str(data_prova).strip():
        date.fromisoformat(str(data_prova).strip()[:10])
        dp_limpa = str(data_prova).strip()[:10]

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    perfil["meta_semana_min"] = int(meta_semana_min)
    perfil["meta_fim_semana_min"] = int(meta_fim_semana_min)
    perfil["data_prova"] = dp_limpa
    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    return perfil


def exportar_caderno_erros_csv(erros: list[dict[str, Any]]) -> str:
    """Gera conteúdo CSV (UTF-8 com BOM para Excel) das anotações do Caderno de Erros."""
    buf = io.StringIO()
    writer = csv.writer(buf, delimiter=";")
    writer.writerow(["Data", "Matéria", "Tópico/Artigo", "Erro/Pegadinha", "Bizu/Correção", "Dominado"])
    for e in erros:
        writer.writerow([
            e["data"],
            e["materia"],
            e.get("topico", ""),
            e["erro_pegadinha"],
            e.get("correcao", ""),
            "Sim" if e.get("revisado") else "Não",
        ])
    return "\ufeff" + buf.getvalue()


def exportar_caderno_erros_markdown(erros: list[dict[str, Any]]) -> str:
    """Gera resumo limpo em Markdown/TXT pronto para revisão rápida ou impressão."""
    linhas = ["# 📓 Caderno de Erros PC-SP (Pegadinhas Vunesp)", ""]
    if not erros:
        linhas.append("Nenhum erro registrado.")
        return "\n".join(linhas)
    for idx, e in enumerate(erros, start=1):
        status = "✅ DOMINADO" if e.get("revisado") else "📌 REVISAR"
        top = f" — {e['topico']}" if e.get("topico") else ""
        linhas.append(f"## {idx}. [{status}] {e['materia']}{top} ({e['data']})")
        linhas.append(f"- **Erro/Pegadinha:** {e['erro_pegadinha']}")
        if e.get("correcao"):
            linhas.append(f"- **Bizu / Lei Seca:** {e['correcao']}")
        linhas.append("")
    return "\n".join(linhas)


def alternar_topico_edital(
    topico_id: str,
    concluido: bool | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[str]:
    """Marca ou desmarca um tópico oficial do Edital Verticalizado PC-SP."""
    if topico_id not in TODOS_TOPICOS_EDITAL:
        raise ValueError(f"Tópico do edital inválido: {topico_id!r}.")

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    atual = set(perfil.get("edital_concluidos", []))
    novo_estado = (topico_id not in atual) if concluido is None else bool(concluido)
    if novo_estado:
        atual.add(topico_id)
    else:
        atual.discard(topico_id)
    perfil["edital_concluidos"] = sorted(atual)
    _salvar_perfil_jogador(perfil, db_path=db_path, cloud=cloud)
    return perfil["edital_concluidos"]


def obter_progresso_edital(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Retorna o avanço geral e por matéria do Edital Verticalizado PC-SP."""
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    feitos = set(perfil.get("edital_concluidos", [])) & set(TODOS_TOPICOS_EDITAL.keys())

    por_materia: list[dict[str, Any]] = []
    for materia in MATERIAS_PCSP:
        topicos = EDITAL_PCSP_TOPICOS.get(materia, ())
        qtd_tot = len(topicos)
        qtd_ok = sum(1 for tid, _ in topicos if tid in feitos)
        perc = round((qtd_ok / qtd_tot) * 100.0, 1) if qtd_tot else 0.0
        por_materia.append(
            {
                "materia": materia,
                "concluidos": qtd_ok,
                "total": qtd_tot,
                "percentual": perc,
                "topicos": [
                    {"id": tid, "titulo": tit, "concluido": tid in feitos}
                    for tid, tit in topicos
                ],
            }
        )

    total_geral = len(TODOS_TOPICOS_EDITAL)
    concluidos_geral = len(feitos)
    return {
        "total_topicos": total_geral,
        "concluidos_qtd": concluidos_geral,
        "percentual": round((concluidos_geral / total_geral) * 100.0, 1) if total_geral else 0.0,
        "concluidos_ids": sorted(feitos),
        "por_materia": por_materia,
    }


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
# CONSULTAS, CHEFÃO SEMANAL, MAPA DE CALOR, RECOMENDAÇÕES E GAMIFICAÇÃO
# =============================================================================


def obter_minutos_dia(
    data: str | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> int:
    """Retorna o total de minutos concluídos na data informada (padrão: hoje)."""
    data_iso = data or date.today().isoformat()

    if cloud is not None:
        rows = _cloud_todas_sessoes_concluidas(cloud)
        return sum(r["duracao_minutos"] for r in rows if r["data"] == data_iso)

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
    """Calcula a ofensiva (Streak) pela Regra 1 (Zero Dias Zerados + Escudos)."""
    ref = hoje or date.today()
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    dias_escudo = set(perfil["escudos_usados_datas"])

    if cloud is not None:
        rows = _cloud_todas_sessoes_concluidas(cloud)
        dias_com_estudo = {r["data"] for r in rows}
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
    inicio_iso, fim_iso = inicio.isoformat(), ref.isoformat()

    mapa: dict[str, tuple[int, int]] = {}
    if cloud is not None:
        for r in _cloud_todas_sessoes_concluidas(cloud):
            if inicio_iso <= r["data"] <= fim_iso:
                m_cur, q_cur = mapa.get(r["data"], (0, 0))
                mapa[r["data"]] = (m_cur + r["duracao_minutos"], q_cur + 1)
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
                (inicio_iso, fim_iso),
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


def obter_mapa_calor(
    hoje: date | None = None,
    semanas: int = 12,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Monta matriz de calor estilo GitHub das últimas `semanas` (Seg a Dom)."""
    ref = hoje or date.today()
    fim_domingo = ref + timedelta(days=(6 - ref.weekday()))
    inicio_segunda = fim_domingo - timedelta(days=(semanas * 7) - 1)
    inicio_iso, fim_iso = inicio_segunda.isoformat(), fim_domingo.isoformat()

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    dias_escudo = set(perfil["escudos_usados_datas"])

    minutos_por_dia: dict[str, int] = {}
    if cloud is not None:
        for r in _cloud_todas_sessoes_concluidas(cloud):
            if inicio_iso <= r["data"] <= fim_iso:
                minutos_por_dia[r["data"]] = minutos_por_dia.get(r["data"], 0) + r["duracao_minutos"]
    else:
        with _connect(db_path) as conn:
            rows = conn.execute(
                """
                SELECT data, COALESCE(SUM(duracao_minutos), 0) AS minutos
                FROM sessoes
                WHERE concluida = 1 AND data BETWEEN ? AND ?
                GROUP BY data
                """,
                (inicio_iso, fim_iso),
            ).fetchall()
        minutos_por_dia = {r["data"]: int(r["minutos"]) for r in rows}

    # Matriz 7 linhas (Seg..Dom) x N colunas (semanas)
    z: list[list[int]] = [[0] * semanas for _ in range(7)]
    hover: list[list[str]] = [[""] * semanas for _ in range(7)]
    x_labels: list[str] = []

    dias_estudados = 0
    dias_meta = 0
    dias_escudo_periodo = 0

    for sem_idx in range(semanas):
        seg_semana = inicio_segunda + timedelta(days=sem_idx * 7)
        x_labels.append(seg_semana.strftime("%d/%m"))
        for dia_sem in range(7):
            dia_atual = seg_semana + timedelta(days=dia_sem)
            dia_iso = dia_atual.isoformat()
            mins = minutos_por_dia.get(dia_iso, 0)
            protegido = dia_iso in dias_escudo
            meta_dia = obter_meta_para_data(dia_atual, perfil)

            if dia_atual > ref:
                nivel = 0
                txt = f"{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}<br>Dia futuro"
            elif mins >= meta_dia:
                nivel = 5
                dias_estudados += 1
                dias_meta += 1
                txt = f"<b>{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}</b><br>👑 {mins} min (Meta de {meta_dia} min batida!)"
            elif mins >= 150:
                nivel = 4
                dias_estudados += 1
                txt = f"<b>{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}</b><br>🔥 {mins} min estudados"
            elif mins >= 60:
                nivel = 3
                dias_estudados += 1
                txt = f"<b>{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}</b><br>✅ {mins} min estudados"
            elif mins > 0:
                nivel = 2
                dias_estudados += 1
                txt = f"<b>{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}</b><br>⚡ {mins} min estudados"
            elif protegido:
                nivel = 1
                dias_escudo_periodo += 1
                txt = f"<b>{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}</b><br>🛡️ Protegido por Escudo de Ofensiva"
            else:
                nivel = 0
                txt = f"<b>{DIAS_SEMANA_PT[dia_sem]} {dia_atual.strftime('%d/%m/%Y')}</b><br>0 min"

            z[dia_sem][sem_idx] = nivel
            hover[dia_sem][sem_idx] = txt

    return {
        "z": z,
        "hover": hover,
        "x_labels": x_labels,
        "y_labels": list(DIAS_SEMANA_PT),
        "dias_estudados": dias_estudados,
        "dias_meta_batida": dias_meta,
        "dias_escudo": dias_escudo_periodo,
    }


def _dano_por_semana(
    sessoes_rows: list[dict[str, Any]],
    questoes_rows: list[dict[str, Any]],
    revisoes_rows: list[dict[str, Any]],
) -> dict[tuple[int, int], dict[str, int]]:
    semanas: dict[tuple[int, int], dict[str, int]] = {}

    def _slot(dt_str: str) -> dict[str, int]:
        d = date.fromisoformat(str(dt_str)[:10])
        iso = d.isocalendar()
        chave = (int(iso[0]), int(iso[1]))
        return semanas.setdefault(chave, {"estudo": 0, "questoes": 0, "revisoes": 0})

    for s in sessoes_rows:
        _slot(s["data"])["estudo"] += int(s["duracao_minutos"])
    for q in questoes_rows:
        _slot(q["data"])["questoes"] += int(q["total_feitas"]) * 2 + int(q["acertos"])
    for r in revisoes_rows:
        if bool(r["concluida"]):
            _slot(r["data_revisao"])["revisoes"] += 40
    return semanas


def _montar_chefe_semanal(
    ref: date,
    dano_semanas: dict[tuple[int, int], dict[str, int]],
) -> dict[str, Any]:
    iso = ref.isocalendar()
    chave = (int(iso[0]), int(iso[1]))
    chefe = CHEFES_SEMANAIS[(int(iso[1]) - 1) % len(CHEFES_SEMANAIS)]

    inicio_sem = ref - timedelta(days=ref.weekday())
    fim_sem = inicio_sem + timedelta(days=6)
    dias_restantes = (fim_sem - ref).days

    slot = dano_semanas.get(chave, {"estudo": 0, "questoes": 0, "revisoes": 0})
    dano_total = slot["estudo"] + slot["questoes"] + slot["revisoes"]
    hp_restante = max(0, HP_CHEFE_SEMANAL - dano_total)
    progresso = min(1.0, dano_total / float(HP_CHEFE_SEMANAL))

    return {
        "nome": chefe["nome"],
        "icone": chefe["icone"],
        "frase": chefe["frase"],
        "semana_label": f"{inicio_sem.strftime('%d/%m')} a {fim_sem.strftime('%d/%m')}",
        "hp_total": HP_CHEFE_SEMANAL,
        "hp_restante": hp_restante,
        "dano_total": dano_total,
        "dano_estudo": slot["estudo"],
        "dano_questoes": slot["questoes"],
        "dano_revisoes": slot["revisoes"],
        "progresso": progresso,
        "progresso_pct": round(progresso * 100.0, 1),
        "derrotado": dano_total >= HP_CHEFE_SEMANAL,
        "dias_restantes": dias_restantes,
    }


def obter_chefe_semanal(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Retorna o estado atual do Chefão da Semana (Operação Vunesp)."""
    ref = hoje or date.today()
    if cloud is not None:
        sessoes = _cloud_todas_sessoes_concluidas(cloud)
        questoes = _cloud_todas_questoes(cloud)
        revisoes = _cloud_todas_revisoes(cloud)
    else:
        with _connect(db_path) as conn:
            sessoes = [
                dict(r)
                for r in conn.execute(
                    "SELECT data, duracao_minutos FROM sessoes WHERE concluida = 1"
                ).fetchall()
            ]
            questoes = [
                dict(r)
                for r in conn.execute("SELECT data, total_feitas, acertos FROM questoes").fetchall()
            ]
            has_rev = conn.execute(
                "SELECT 1 FROM sqlite_master WHERE type='table' AND name='revisoes'"
            ).fetchone()
            revisoes = (
                [dict(r) for r in conn.execute("SELECT data_revisao, concluida FROM revisoes").fetchall()]
                if has_rev
                else []
            )

    dano_map = _dano_por_semana(sessoes, questoes, revisoes)
    return _montar_chefe_semanal(ref, dano_map)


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
        return _agregar_desempenho_questoes(_cloud_todas_questoes(cloud))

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
        return _cloud_todas_sessoes_concluidas(cloud)[:limite]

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
        rows = _cloud_todas_questoes(cloud)[:limite]
        return [
            {
                **r,
                "taxa_acerto": round((r["acertos"] / r["total_feitas"]) * 100.0, 1),
            }
            for r in rows
        ]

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
        return _cloud_todas_falhas(cloud)[:limite]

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


def _calcular_recomendacoes_de_dados(
    ref: date,
    sessoes_rows: list[dict[str, Any]],
    questoes_rows: list[dict[str, Any]],
) -> list[dict[str, Any]]:
    inicio_7d = (ref - timedelta(days=6)).isoformat()
    fim_7d = ref.isoformat()

    sessoes_7d: dict[str, int] = {}
    ultima_sessao: dict[str, str] = {}
    for r in sessoes_rows:
        dia_s = str(r["data"])[:10]
        mat = r["materia"]
        if inicio_7d <= dia_s <= fim_7d:
            sessoes_7d[mat] = sessoes_7d.get(mat, 0) + int(r["duracao_minutos"])
        if mat not in ultima_sessao or dia_s > ultima_sessao[mat]:
            ultima_sessao[mat] = dia_s

    questoes_map: dict[str, tuple[int, int]] = {}
    for r in questoes_rows:
        mat = r["materia"]
        tot, ac = questoes_map.get(mat, (0, 0))
        questoes_map[mat] = (tot + int(r["total_feitas"]), ac + int(r["acertos"]))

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


def obter_recomendacoes_foco(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Calcula índice de prioridade (0-100) e recomendação prática por matéria da PC-SP."""
    ref = hoje or date.today()

    if cloud is not None:
        return _calcular_recomendacoes_de_dados(
            ref,
            _cloud_todas_sessoes_concluidas(cloud),
            _cloud_todas_questoes(cloud),
        )

    with _connect(db_path) as conn:
        sessoes_rows = [
            dict(r)
            for r in conn.execute(
                "SELECT data, materia, duracao_minutos FROM sessoes WHERE concluida = 1"
            ).fetchall()
        ]
        questoes_rows = [
            dict(r)
            for r in conn.execute("SELECT materia, total_feitas, acertos FROM questoes").fetchall()
        ]
    return _calcular_recomendacoes_de_dados(ref, sessoes_rows, questoes_rows)


def obter_gamificacao(
    hoje: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Calcula XP, Moedas, Patente, Medalhas, Escudos, Chefão Semanal e fala inteligente."""
    ref = hoje or date.today()
    hoje_iso = ref.isoformat()
    ontem_iso = (ref - timedelta(days=1)).isoformat()
    anteontem_iso = (ref - timedelta(days=2)).isoformat()

    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)

    if cloud is not None:
        sessoes_rows = _cloud_todas_sessoes_concluidas(cloud)
        questoes_rows = _cloud_todas_questoes(cloud)
        total_falhas = len(_cloud_todas_falhas(cloud))
        revisoes_rows = _cloud_todas_revisoes(cloud)
    else:
        with _connect(db_path) as conn:
            sessoes_rows = [
                dict(r)
                for r in conn.execute(
                    """
                    SELECT data, materia, duracao_minutos, tipo_sessao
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
    meta_hoje = obter_meta_para_data(ref, perfil)
    bateu_meta_algum_dia = any(
        m >= obter_meta_para_data(date.fromisoformat(d), perfil)
        for d, m in minutos_por_dia.items()
    )

    data_prova = perfil.get("data_prova")
    dias_para_prova = (date.fromisoformat(data_prova) - ref).days if data_prova else None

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

    pode_salvar_ontem = (
        perfil["escudos_ofensiva"] > 0
        and (ontem_iso not in dias_validos)
        and (anteontem_iso in dias_validos)
    )

    # Chefão Semanal + vitórias acumuladas
    dano_semanas = _dano_por_semana(sessoes_rows, questoes_rows, revisoes_rows)
    chefe_semanal = _montar_chefe_semanal(ref, dano_semanas)
    chefes_derrotados = sum(
        1
        for slot in dano_semanas.values()
        if (slot["estudo"] + slot["questoes"] + slot["revisoes"]) >= HP_CHEFE_SEMANAL
    )

    edital_concluidos = [
        tid for tid in perfil.get("edital_concluidos", []) if tid in TODOS_TOPICOS_EDITAL
    ]
    trilhas_resumo = tr.calcular_resumo_trilhas(perfil.get("trilhas_concluidas", []))
    sala_resumo = sala.calcular_resumo_sala(perfil.get("aulas_concluidas", []))

    # Fórmula de XP e Moedas Táticas
    xp_sessoes = int(round(minutos_normal * 2 + minutos_resgate * 1.5))
    xp_questoes = total_questoes * 2 + total_acertos * 3
    xp_streak = streak * 25
    xp_revisoes = revisoes_concluidas * 25
    xp_edital = len(edital_concluidos) * 10
    xp_chefes = chefes_derrotados * 250
    xp_trilhas = trilhas_resumo["xp_total_trilhas"]
    xp_aulas = sala_resumo["xp_total_aulas"]
    xp_total = (
        xp_sessoes + xp_questoes + xp_streak + xp_revisoes + xp_edital + xp_chefes + xp_trilhas + xp_aulas
    )

    moedas_ganhas = (
        (xp_total // 5)
        + (revisoes_concluidas * 15)
        + (chefes_derrotados * 80)
        + trilhas_resumo["moedas_total_trilhas"]
        + sala_resumo["moedas_total_aulas"]
    )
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
            "descricao": "Bater a meta diária concluída em um dia",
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
        {
            "id": "caca_chefe",
            "icone": "👾",
            "titulo": "Caçador de Chefão",
            "descricao": "Derrotar um Chefão da Semana (1.000 HP)",
            "desbloqueada": chefes_derrotados >= 1,
        },
        {
            "id": "trilha_00",
            "icone": "🗺️",
            "titulo": "Recruta da Trilha",
            "descricao": "Concluir 100% da Trilha 00",
            "desbloqueada": trilhas_resumo["trilha_00_completa"],
        },
        {
            "id": "trilhas_5",
            "icone": "🧭",
            "titulo": "Desbravador (5 Trilhas)",
            "descricao": "Completar 5 trilhas do cronograma",
            "desbloqueada": trilhas_resumo["trilhas_completas_qtd"] >= 5,
        },
        {
            "id": "trilhas_10",
            "icone": "⚔️",
            "titulo": "Veterano das Trilhas",
            "descricao": "Completar 10 trilhas do cronograma",
            "desbloqueada": trilhas_resumo["trilhas_completas_qtd"] >= 10,
        },
        {
            "id": "trilhas_all",
            "icone": "👑",
            "titulo": "Mestre da Trilha PC-SP",
            "descricao": "Concluir todas as 19 trilhas (00 a 18)",
            "desbloqueada": (
                trilhas_resumo["total_trilhas"] > 0
                and trilhas_resumo["trilhas_completas_qtd"] >= trilhas_resumo["total_trilhas"]
            ),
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
            "titulo": f"Meta do Dia ({meta_hoje} min)",
            "meta_txt": f"Atingir {meta_hoje} min hoje ({min(minutos_hoje, meta_hoje)}/{meta_hoje})",
            "progresso": min(1.0, minutos_hoje / float(meta_hoje)),
            "concluida": minutos_hoje >= meta_hoje,
            "recompensa": f"+{meta_hoje * 2} XP",
        },
    ]

    # Matéria #1 crítica para fala inteligente do Inspetor Caramelo
    recs = _calcular_recomendacoes_de_dados(ref, sessoes_rows, questoes_rows)
    top_critica = recs[0] if recs else None

    if minutos_hoje >= meta_hoje:
        humor_mascote = "feliz"
        fala_mascote = (
            f"Aí sim, {nome_patente}! {minutos_hoje} min fechados hoje — meta de {meta_hoje} min cumprida no padrão PC-SP! "
            "Sua ofensiva está blindada e o distintivo cada vez mais perto!"
        )
    elif minutos_hoje > 0:
        faltam = meta_hoje - minutos_hoje
        humor_mascote = "foco"
        fala_mascote = (
            f"Boa, {nome_patente}! Já garantimos {minutos_hoje} min hoje e a ofensiva tá viva. "
            f"Faltam {faltam} min pra meta de hoje ({meta_hoje} min)"
        )
        if not chefe_semanal["derrotado"]:
            fala_mascote += f" e {chefe_semanal['hp_restante']} HP para derrubar o {chefe_semanal['nome']}!"
        else:
            fala_mascote += " — bora mais um bloco na lupa!"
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

    if top_critica and (total_sessoes > 0 or total_questoes > 0) and humor_mascote != "feliz":
        fala_mascote += (
            f" 🎯 Alvo #1 de hoje: {top_critica['materia']} "
            f"(urgência {top_critica['score_prioridade']:.0f}/100)."
        )
    if revisoes_hoje_pendentes > 0 and humor_mascote != "feliz":
        fala_mascote += f" 🧠 Você tem {revisoes_hoje_pendentes} revisão(ões) espaçada(s) esperando hoje!"

    return {
        "xp_total": xp_total,
        "moedas_ganhas": moedas_ganhas,
        "moedas_saldo": moedas_saldo,
        "escudos_ofensiva": int(perfil["escudos_ofensiva"]),
        "itens_comprados": list(perfil["itens_comprados"]),
        "itens_equipados": list(perfil["itens_equipados"]),
        "edital_concluidos_qtd": len(edital_concluidos),
        "edital_total_qtd": len(TODOS_TOPICOS_EDITAL),
        "trilhas_resumo": trilhas_resumo,
        "sala_resumo": sala_resumo,
        "chefe_semanal": chefe_semanal,
        "chefes_derrotados": chefes_derrotados,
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
        "meta_hoje": meta_hoje,
        "meta_semana_min": int(perfil.get("meta_semana_min") or META_DIARIA_MINUTOS),
        "meta_fim_semana_min": int(perfil.get("meta_fim_semana_min") or META_DIARIA_MINUTOS),
        "data_prova": data_prova,
        "dias_para_prova": dias_para_prova,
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
        for tabela_extra in ("revisoes", "caderno_erros", "fila_revisao_questoes", "anotacoes_aulas"):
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
                "('sessoes', 'questoes', 'motivos_falha', 'revisoes', 'caderno_erros', 'fila_revisao_questoes')"
            )
    return removidos


# =============================================================================
# REVISÃO ESPAÇADA AUTOMÁTICA DE QUESTÕES & ANOTAÇÕES DAS AULAS
# =============================================================================

INTERVALOS_REVISAO_DIAS: tuple[int, ...] = (1, 7, 15, 30)


def _proximo_intervalo_dias(etapa_atual: int, acertou: bool) -> int:
    if not acertou:
        return INTERVALOS_REVISAO_DIAS[0]
    for d in INTERVALOS_REVISAO_DIAS:
        if d > etapa_atual:
            return d
    return INTERVALOS_REVISAO_DIAS[-1]


def enfileirar_questao_revisao(
    qid: str,
    fonte: str,
    materia: str,
    enunciado: str,
    alternativas: dict[str, str],
    correta: str,
    explicacao: str = "",
    ref_date: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> None:
    """Enfileira ou reinicia uma questão errada na fila de Revisão Espaçada (1d -> 7d -> 15d -> 30d)."""
    hoje = ref_date or date.today()
    prox = (hoje + timedelta(days=1)).isoformat()
    hoje_iso = hoje.isoformat()
    opcoes_json = json.dumps(alternativas, ensure_ascii=False)
    qid_str = str(qid).strip()
    if not qid_str:
        return

    if cloud is not None:
        tag = f"REV_Q|{qid_str}"
        existentes = sb.rest_request(
            cloud,
            "GET",
            "caderno_erros",
            params=[("select", "id,topico"), ("topico", f"eq.{tag}"), ("limit", "1")],
        ) or []
        payload_meta = json.dumps(
            {
                "qid": qid_str,
                "fonte": fonte,
                "enunciado": enunciado,
                "alternativas": alternativas,
                "correta": correta,
                "explicacao": explicacao,
                "etapa_dias": 1,
                "acertos_seguidos": 0,
                "proxima_revisao": prox,
            },
            ensure_ascii=False,
        )
        if existentes:
            sb.rest_request(
                cloud,
                "PATCH",
                "caderno_erros",
                params=[("id", f"eq.{existentes[0]['id']}")],
                body={"data": hoje_iso, "materia": materia, "erro_pegadinha": enunciado[:200], "correcao": payload_meta, "revisado": False},
            )
        else:
            sb.rest_request(
                cloud,
                "POST",
                "caderno_erros",
                body={
                    "data": hoje_iso,
                    "materia": materia,
                    "topico": tag,
                    "erro_pegadinha": enunciado[:200],
                    "correcao": payload_meta,
                    "revisado": False,
                },
            )
        return

    with _connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO fila_revisao_questoes (
                qid, fonte, materia, enunciado, opcoes_json, correta, explicacao,
                etapa_dias, acertos_seguidos, proxima_revisao, criado_em, ultima_revisao
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, 1, 0, ?, ?, NULL)
            ON CONFLICT(qid) DO UPDATE SET
                materia = excluded.materia,
                enunciado = excluded.enunciado,
                opcoes_json = excluded.opcoes_json,
                correta = excluded.correta,
                explicacao = excluded.explicacao,
                etapa_dias = 1,
                acertos_seguidos = 0,
                proxima_revisao = excluded.proxima_revisao
            """,
            (qid_str, fonte, materia, enunciado, opcoes_json, correta, explicacao, prox, hoje_iso),
        )


def listar_revisoes_questoes(
    apenas_pendentes: bool = True,
    ref_date: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Lista questões da fila de Revisão Espaçada (pendentes até hoje ou todas)."""
    hoje_iso = (ref_date or date.today()).isoformat()
    itens: list[dict[str, Any]] = []

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "caderno_erros",
            params=[("select", "id,data,materia,topico,correcao,revisado"), ("topico", "like.REV_Q|*")],
        ) or []
        for r in rows:
            try:
                meta = json.loads(r.get("correcao") or "{}")
            except ValueError:
                continue
            prox = str(meta.get("proxima_revisao") or hoje_iso)
            if apenas_pendentes and prox > hoje_iso:
                continue
            itens.append(
                {
                    "id": int(r["id"]),
                    "qid": meta.get("qid", ""),
                    "fonte": meta.get("fonte", "arena"),
                    "materia": r["materia"],
                    "enunciado": meta.get("enunciado", ""),
                    "alternativas": meta.get("alternativas", {}),
                    "correta": meta.get("correta", "A"),
                    "explicacao": meta.get("explicacao", ""),
                    "etapa_dias": int(meta.get("etapa_dias", 1)),
                    "acertos_seguidos": int(meta.get("acertos_seguidos", 0)),
                    "proxima_revisao": prox,
                }
            )
        itens.sort(key=lambda x: (x["proxima_revisao"], x["id"]))
        return itens

    with _connect(db_path) as conn:
        has_t = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='fila_revisao_questoes'"
        ).fetchone()
        if not has_t:
            return []
        where = "WHERE proxima_revisao <= ?" if apenas_pendentes else ""
        args = (hoje_iso,) if apenas_pendentes else ()
        rows = conn.execute(
            f"""
            SELECT id, qid, fonte, materia, enunciado, opcoes_json, correta, explicacao,
                   etapa_dias, acertos_seguidos, proxima_revisao
            FROM fila_revisao_questoes
            {where}
            ORDER BY proxima_revisao ASC, id ASC
            """,
            args,
        ).fetchall()
        for r in rows:
            try:
                alts = json.loads(r["opcoes_json"])
            except ValueError:
                alts = {}
            itens.append(
                {
                    "id": int(r["id"]),
                    "qid": r["qid"],
                    "fonte": r["fonte"],
                    "materia": r["materia"],
                    "enunciado": r["enunciado"],
                    "alternativas": alts,
                    "correta": r["correta"],
                    "explicacao": r["explicacao"],
                    "etapa_dias": int(r["etapa_dias"]),
                    "acertos_seguidos": int(r["acertos_seguidos"]),
                    "proxima_revisao": str(r["proxima_revisao"])[:10],
                }
            )
    return itens


def registrar_resposta_revisao(
    rev_id: int,
    acertou: bool,
    ref_date: date | None = None,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Atualiza intervalo espaçado (1->7->15->30d) e registra questão feita para XP."""
    hoje = ref_date or date.today()
    hoje_iso = hoje.isoformat()

    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "caderno_erros",
            params=[("select", "id,materia,correcao"), ("id", f"eq.{int(rev_id)}"), ("limit", "1")],
        ) or []
        if not rows:
            return {"etapa_dias": 1, "proxima_revisao": hoje_iso}
        meta = json.loads(rows[0].get("correcao") or "{}")
        etapa_atual = int(meta.get("etapa_dias", 1))
        nova_etapa = _proximo_intervalo_dias(etapa_atual, acertou)
        prox = (hoje + timedelta(days=nova_etapa)).isoformat()
        meta["etapa_dias"] = nova_etapa
        meta["acertos_seguidos"] = (int(meta.get("acertos_seguidos", 0)) + 1) if acertou else 0
        meta["proxima_revisao"] = prox
        sb.rest_request(
            cloud,
            "PATCH",
            "caderno_erros",
            params=[("id", f"eq.{int(rev_id)}")],
            body={"correcao": json.dumps(meta, ensure_ascii=False), "revisado": bool(acertou)},
        )
        registrar_questoes(rows[0]["materia"], 1, 1 if acertou else 0, data=hoje_iso, db_path=db_path, cloud=cloud)
        return {"etapa_dias": nova_etapa, "proxima_revisao": prox, "acertos_seguidos": meta["acertos_seguidos"]}

    with _connect(db_path) as conn:
        row = conn.execute(
            "SELECT materia, etapa_dias, acertos_seguidos FROM fila_revisao_questoes WHERE id = ?",
            (int(rev_id),),
        ).fetchone()
        if not row:
            return {"etapa_dias": 1, "proxima_revisao": hoje_iso, "acertos_seguidos": 0}
        etapa_atual = int(row["etapa_dias"])
        nova_etapa = _proximo_intervalo_dias(etapa_atual, acertou)
        novos_acertos = (int(row["acertos_seguidos"]) + 1) if acertou else 0
        prox = (hoje + timedelta(days=nova_etapa)).isoformat()
        conn.execute(
            """
            UPDATE fila_revisao_questoes
            SET etapa_dias = ?, acertos_seguidos = ?, proxima_revisao = ?, ultima_revisao = ?
            WHERE id = ?
            """,
            (nova_etapa, novos_acertos, prox, hoje_iso, int(rev_id)),
        )
        materia_row = row["materia"]
    registrar_questoes(materia_row, 1, 1 if acertou else 0, data=hoje_iso, db_path=db_path, cloud=cloud)
    return {"etapa_dias": nova_etapa, "proxima_revisao": prox, "acertos_seguidos": novos_acertos}


def salvar_anotacao_aula(
    aula_id: str,
    texto: str,
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> None:
    """Salva ou atualiza anotação pessoal de uma aula da Sala de Aula."""
    hoje_iso = date.today().isoformat()
    aid = str(aula_id).strip()
    conteudo = (texto or "").strip()

    if cloud is not None:
        tag = f"NOTA_AULA|{aid}"
        existentes = sb.rest_request(
            cloud,
            "GET",
            "caderno_erros",
            params=[("select", "id"), ("topico", f"eq.{tag}"), ("limit", "1")],
        ) or []
        if existentes:
            sb.rest_request(
                cloud,
                "PATCH",
                "caderno_erros",
                params=[("id", f"eq.{existentes[0]['id']}")],
                body={"data": hoje_iso, "correcao": conteudo},
            )
        elif conteudo:
            sb.rest_request(
                cloud,
                "POST",
                "caderno_erros",
                body={
                    "data": hoje_iso,
                    "materia": "Língua Portuguesa",
                    "topico": tag,
                    "erro_pegadinha": f"Anotação Aula {aid}",
                    "correcao": conteudo,
                    "revisado": True,
                },
            )
        return

    with _connect(db_path) as conn:
        conn.execute(
            """
            INSERT INTO anotacoes_aulas (aula_id, texto, atualizado_em)
            VALUES (?, ?, ?)
            ON CONFLICT(aula_id) DO UPDATE SET
                texto = excluded.texto,
                atualizado_em = excluded.atualizado_em
            """,
            (aid, conteudo, hoje_iso),
        )


def obter_anotacoes_aulas(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, str]:
    """Retorna mapa {aula_id: texto} com todas as anotações pessoais das aulas."""
    if cloud is not None:
        rows = sb.rest_request(
            cloud,
            "GET",
            "caderno_erros",
            params=[("select", "topico,correcao"), ("topico", "like.NOTA_AULA|*")],
        ) or []
        out: dict[str, str] = {}
        for r in rows:
            top = str(r.get("topico") or "")
            if top.startswith("NOTA_AULA|"):
                out[top.split("|", 1)[1]] = str(r.get("correcao") or "")
        return out

    with _connect(db_path) as conn:
        has_t = conn.execute(
            "SELECT 1 FROM sqlite_master WHERE type='table' AND name='anotacoes_aulas'"
        ).fetchone()
        if not has_t:
            return {}
        rows = conn.execute("SELECT aula_id, texto FROM anotacoes_aulas").fetchall()
        return {str(r["aula_id"]): str(r["texto"]) for r in rows}


def gerar_ciclo_semanal(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> list[dict[str, Any]]:
    """Gera um ciclo semanal (Seg-Dom) personalizado conforme metas e pontos fracos do candidato."""
    perfil = obter_perfil_jogador(db_path=db_path, cloud=cloud)
    recs = obter_recomendacoes_foco(db_path=db_path, cloud=cloud)
    materias_prio = [r["materia"] for r in recs] if recs else list(MATERIAS_PCSP)

    meta_sem = int(perfil.get("meta_semana_min") or META_DIARIA_MINUTOS)
    meta_fds = int(perfil.get("meta_fim_semana_min") or META_DIARIA_MINUTOS)

    dias = [
        ("Segunda-feira", meta_sem, materias_prio[0 % len(materias_prio)], materias_prio[1 % len(materias_prio)]),
        ("Terça-feira", meta_sem, materias_prio[2 % len(materias_prio)], materias_prio[3 % len(materias_prio)]),
        ("Quarta-feira", meta_sem, materias_prio[4 % len(materias_prio)], materias_prio[0 % len(materias_prio)]),
        ("Quinta-feira", meta_sem, materias_prio[5 % len(materias_prio)], materias_prio[1 % len(materias_prio)]),
        ("Sexta-feira", meta_sem, materias_prio[6 % len(materias_prio)], materias_prio[2 % len(materias_prio)]),
        ("Sábado", meta_fds, "Simulado Geral / Arena Vunesp", "Revisão Espaçada"),
        ("Domingo", meta_fds, "Prova Escrita & Lei Seca", "Revisão Espaçada + Flashcards"),
    ]

    ciclo: list[dict[str, Any]] = []
    for nome_dia, meta_min, foco_1, foco_2 in dias:
        min_teoria = int(round(meta_min * 0.45))
        min_questoes = int(round(meta_min * 0.35))
        min_revisao = max(15, meta_min - min_teoria - min_questoes)
        ciclo.append(
            {
                "dia": nome_dia,
                "meta_min": meta_min,
                "foco_principal": foco_1,
                "foco_secundario": foco_2,
                "min_teoria": min_teoria,
                "min_questoes": min_questoes,
                "min_revisao": min_revisao,
            }
        )
    return ciclo


def calcular_termometro_aprovacao(
    db_path: Path | str | None = None,
    cloud: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Calcula índice de prontidão (0-100%) combinando taxa de acerto, sala de aula, edital e ofensiva."""
    gam = obter_gamificacao(db_path=db_path, cloud=cloud)
    desempenho = obter_desempenho_materias(db_path=db_path, cloud=cloud)
    tot_q = sum(d["total_feitas"] for d in desempenho)
    tot_ac = sum(d["acertos"] for d in desempenho)
    taxa_acerto = (tot_ac / tot_q) * 100.0 if tot_q else 0.0

    sala_perc = float((gam.get("sala_resumo") or {}).get("percentual_geral") or 0.0)
    edital_tot = max(1, int(gam.get("edital_total_qtd") or 1))
    edital_perc = (int(gam.get("edital_concluidos_qtd") or 0) / edital_tot) * 100.0
    streak_score = min(100.0, float(gam.get("streak") or 0) * 10.0)

    # Peso: 50% acertos, 20% sala, 15% edital, 15% consistência
    indice = round(
        (min(100.0, taxa_acerto) * 0.50)
        + (sala_perc * 0.20)
        + (edital_perc * 0.15)
        + (streak_score * 0.15),
        1,
    )

    if indice >= 75:
        nivel_txt = "🔥 Nível Competitivo (Ritmo de Aprovação!)"
    elif indice >= 50:
        nivel_txt = "📈 Em Evolução Firme (Ajuste os pontos fracos)"
    elif tot_q > 0 or sala_perc > 0:
        nivel_txt = "🛡️ Fase de Construção de Base"
    else:
        nivel_txt = "🚀 Início da Jornada"

    return {
        "indice": indice,
        "taxa_acerto": round(taxa_acerto, 1),
        "sala_perc": round(sala_perc, 1),
        "edital_perc": round(edital_perc, 1),
        "nivel_texto": nivel_txt,
    }
