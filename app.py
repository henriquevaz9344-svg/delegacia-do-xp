"""Aplicativo web local gamificado de foco e consistência nos estudos para PC-SP."""

from __future__ import annotations

from datetime import date
import os
import time
from typing import Any

import pandas as pd
import plotly.graph_objects as go
import streamlit as st
import streamlit.components.v1 as components

import database as db
from mascote import render_inspetor_caramelo_html
import supabase_client as sb

st.set_page_config(
    page_title="Delegacia do XP | Operação PC-SP",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="collapsed",
)

CUSTOM_CSS = """
<style>
    .block-container {
        padding-top: 4.25rem;
        padding-bottom: 2.5rem;
        max-width: 1200px;
    }

    /* Animações do Mascote e HUD */
    @keyframes floatMascot {
        0%, 100% { transform: translateY(0px); }
        50% { transform: translateY(-6px); }
    }
    @keyframes blinkEyes {
        0%, 92%, 100% { transform: scaleY(1); }
        96% { transform: scaleY(0.12); }
    }
    @keyframes sparkleSpin {
        0%, 100% { opacity: 1; transform: scale(1); }
        50% { opacity: 0.65; transform: scale(1.08); }
    }
    @keyframes alertPulse {
        0%, 100% { transform: scale(1); }
        50% { transform: scale(1.13); }
    }
    @keyframes loupeMove {
        0%, 100% { transform: rotate(0deg); }
        50% { transform: rotate(-6deg); }
    }
    @keyframes shimmerBar {
        0% { background-position: -200% 0; }
        100% { background-position: 200% 0; }
    }
    @keyframes timerGlow {
        0%, 100% { box-shadow: 0 0 0 0 rgba(34, 197, 94, 0.25); border-color: #22C55E; }
        50% { box-shadow: 0 0 24px 2px rgba(34, 197, 94, 0.45); border-color: #4ADE80; }
    }
    @keyframes popIn {
        from { opacity: 0; transform: translateY(8px); }
        to { opacity: 1; transform: translateY(0); }
    }

    .caramelo-wrap {
        animation: floatMascot 3.2s ease-in-out infinite;
    }
    .caramelo-eyes {
        transform-box: fill-box;
        transform-origin: center;
        animation: blinkEyes 4.5s infinite;
    }
    .caramelo-sparkle {
        transform-box: fill-box;
        transform-origin: center;
        animation: sparkleSpin 1.8s ease-in-out infinite;
    }
    .caramelo-alert-badge {
        transform-box: fill-box;
        transform-origin: center;
        animation: alertPulse 1.3s ease-in-out infinite;
    }
    .caramelo-loupe {
        transform-box: fill-box;
        transform-origin: 120px 115px;
        animation: loupeMove 2.8s ease-in-out infinite;
    }

    /* HUD Principal Gamificado */
    .hud-banner {
        background: linear-gradient(135deg, #111827 0%, #162238 60%, #131A2A 100%);
        border: 1px solid #24324B;
        border-radius: 18px;
        padding: 1.15rem 1.4rem;
        margin-bottom: 1.25rem;
        animation: popIn 0.35s ease-out;
    }
    .hero-title {
        font-size: 1.65rem;
        font-weight: 800;
        line-height: 1.25;
        letter-spacing: -0.02em;
        color: #F8FAFC;
        margin: 0;
    }
    .speech-bubble {
        position: relative;
        background: #0B1220;
        border: 1px solid #2B3B58;
        border-radius: 14px;
        padding: 0.75rem 1rem;
        margin-top: 0.55rem;
        color: #E2E8F0;
        font-size: 0.94rem;
        line-height: 1.4;
    }
    .speech-author {
        font-size: 0.75rem;
        font-weight: 700;
        color: #FACC15;
        text-transform: uppercase;
        letter-spacing: 0.05em;
        margin-bottom: 0.2rem;
    }
    .pill-row {
        display: flex;
        flex-wrap: wrap;
        gap: 0.55rem;
        margin-top: 0.75rem;
    }
    .game-pill {
        display: inline-flex;
        align-items: center;
        gap: 0.35rem;
        padding: 0.3rem 0.75rem;
        border-radius: 999px;
        font-size: 0.84rem;
        font-weight: 700;
        border: 1px solid #2D3D5A;
        background: rgba(15, 23, 42, 0.85);
        color: #F8FAFC;
    }
    .pill-xp { border-color: rgba(250, 204, 21, 0.45); color: #FDE047; }
    .pill-streak { border-color: rgba(249, 115, 22, 0.5); color: #FB923C; }
    .pill-rank { border-color: rgba(56, 189, 248, 0.45); color: #7DD3FC; }
    .pill-medal { border-color: rgba(34, 197, 94, 0.45); color: #4ADE80; }

    .xp-track {
        width: 100%;
        height: 12px;
        background: #0B1220;
        border-radius: 999px;
        overflow: hidden;
        border: 1px solid #26344D;
        margin-top: 0.65rem;
    }
    .xp-fill {
        height: 100%;
        border-radius: 999px;
        background: linear-gradient(90deg, #22C55E 0%, #38BDF8 50%, #FACC15 100%);
        background-size: 200% 100%;
        animation: shimmerBar 3.5s linear infinite;
        transition: width 0.5s ease;
    }
    .xp-caption {
        font-size: 0.78rem;
        color: #94A3B8;
        margin-top: 0.25rem;
        display: flex;
        justify-content: space-between;
    }

    /* Cards de Missões, Recomendações e Medalhas */
    .quest-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 0.85rem 1rem;
        animation: popIn 0.35s ease-out;
    }
    .quest-done {
        border-color: rgba(34, 197, 94, 0.55);
        background: linear-gradient(145deg, rgba(34, 197, 94, 0.12), #131A2A);
    }
    .quest-head {
        display: flex;
        justify-content: space-between;
        align-items: center;
        font-weight: 700;
        color: #F8FAFC;
        font-size: 0.94rem;
    }
    .quest-xp {
        font-size: 0.75rem;
        font-weight: 700;
        color: #FACC15;
    }
    .quest-desc {
        font-size: 0.82rem;
        color: #94A3B8;
        margin: 0.25rem 0 0.45rem 0;
    }

    .rec-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 1rem 1.1rem;
        height: 100%;
        animation: popIn 0.35s ease-out;
    }
    .rec-high { border-left: 4px solid #EF4444; }
    .rec-med  { border-left: 4px solid #F59E0B; }
    .rec-low  { border-left: 4px solid #22C55E; }
    .rec-rank {
        font-size: 0.76rem;
        font-weight: 700;
        color: #94A3B8;
        text-transform: uppercase;
        letter-spacing: 0.04em;
    }
    .rec-title {
        font-size: 1.06rem;
        font-weight: 700;
        color: #F8FAFC;
        margin: 0.2rem 0 0.35rem 0;
    }
    .rec-stats {
        font-size: 0.82rem;
        color: #CBD5E1;
        margin-bottom: 0.45rem;
    }
    .rec-action {
        font-size: 0.84rem;
        color: #94A3B8;
        line-height: 1.35;
    }

    .medal-card {
        background: #131A2A;
        border: 1px solid #1E293B;
        border-radius: 14px;
        padding: 1rem;
        text-align: center;
        min-height: 150px;
        animation: popIn 0.35s ease-out;
    }
    .medal-unlocked {
        border: 1px solid rgba(250, 204, 21, 0.55);
        background: linear-gradient(145deg, rgba(250, 204, 21, 0.12), #131A2A);
        box-shadow: 0 4px 18px rgba(250, 204, 21, 0.08);
    }
    .medal-locked {
        opacity: 0.48;
        filter: grayscale(0.8);
    }
    .medal-icon { font-size: 2.1rem; margin-bottom: 0.35rem; }
    .medal-name { font-weight: 700; color: #F8FAFC; font-size: 0.95rem; }
    .medal-desc { font-size: 0.8rem; color: #94A3B8; margin-top: 0.25rem; }
    .medal-tag {
        display: inline-block;
        margin-top: 0.5rem;
        padding: 0.15rem 0.55rem;
        border-radius: 999px;
        font-size: 0.7rem;
        font-weight: 700;
    }
    .tag-ok { background: rgba(34, 197, 94, 0.2); color: #4ADE80; }
    .tag-lock { background: rgba(148, 163, 184, 0.15); color: #94A3B8; }

    /* Timer Card */
    .timer-card {
        background: linear-gradient(145deg, #131A2A 0%, #0F172A 100%);
        border: 1px solid #1E293B;
        border-radius: 16px;
        padding: 1.6rem 1.5rem;
        text-align: center;
        margin: 0.75rem 0 1.25rem 0;
    }
    .timer-running {
        animation: timerGlow 2.4s ease-in-out infinite;
    }
    .timer-badge {
        display: inline-block;
        padding: 0.25rem 0.75rem;
        border-radius: 999px;
        font-size: 0.8rem;
        font-weight: 600;
        letter-spacing: 0.04em;
        text-transform: uppercase;
        margin-bottom: 0.65rem;
    }
    .badge-normal {
        background-color: rgba(34, 197, 94, 0.15);
        color: #4ADE80;
        border: 1px solid rgba(34, 197, 94, 0.35);
    }
    .badge-resgate {
        background-color: rgba(245, 158, 11, 0.15);
        color: #FBBF24;
        border: 1px solid rgba(245, 158, 11, 0.35);
    }
    .timer-digits {
        font-family: 'Consolas', 'Courier New', monospace;
        font-size: 4.5rem;
        font-weight: 800;
        line-height: 1.05;
        color: #F8FAFC;
        margin: 0.2rem 0;
    }
    .timer-meta {
        color: #94A3B8;
        font-size: 0.95rem;
        margin-top: 0.4rem;
    }
    .cloud-bar {
        display: flex;
        align-items: center;
        justify-content: space-between;
        background: rgba(15, 23, 42, 0.72);
        border: 1px solid #1E293B;
        border-radius: 12px;
        padding: 0.45rem 0.9rem;
        margin-bottom: 0.85rem;
        font-size: 0.84rem;
        color: #CBD5E1;
    }
    .login-box {
        background: linear-gradient(135deg, #111827 0%, #162238 65%, #131A2A 100%);
        border: 1px solid #24324B;
        border-radius: 18px;
        padding: 1.4rem 1.6rem;
        margin-bottom: 1rem;
    }
    @media (max-width: 768px) {
        .block-container {
            padding-top: 3.6rem;
            padding-left: 0.85rem;
            padding-right: 0.85rem;
        }
        .hero-title {
            font-size: 1.28rem;
        }
        .timer-digits {
            font-size: 3.15rem;
        }
    }
</style>
"""


def _obter_config_supabase() -> tuple[str, str, str] | None:
    """Lê URL e chave publicável do Supabase via st.secrets ou variáveis de ambiente."""
    if os.environ.get("DELEGACIA_FORCE_LOCAL") == "1":
        return None

    url = ""
    key = ""
    allowed_email = ""
    try:
        url = str(st.secrets.get("SUPABASE_URL", "")).strip()
        key = str(
            st.secrets.get("SUPABASE_PUBLISHABLE_KEY", "")
            or st.secrets.get("SUPABASE_KEY", "")
        ).strip()
        allowed_email = str(st.secrets.get("ALLOWED_EMAIL", "")).strip().lower()
    except Exception:
        pass

    if not url:
        url = os.environ.get("SUPABASE_URL", "").strip()
    if not key:
        key = (
            os.environ.get("SUPABASE_PUBLISHABLE_KEY", "").strip()
            or os.environ.get("SUPABASE_KEY", "").strip()
        )
    if not allowed_email:
        allowed_email = os.environ.get("ALLOWED_EMAIL", "").strip().lower()

    if url and key:
        return url, key, allowed_email
    return None


def _render_tela_login_nuvem(sb_url: str, sb_key: str, allowed_email: str) -> None:
    """Tela de autenticação segura (Supabase Auth + RLS) para sincronização entre dispositivos."""
    _, col_centro, _ = st.columns([0.15, 0.7, 0.15])
    with col_centro:
        c_masc, c_txt = st.columns([0.34, 0.66], vertical_alignment="center")
        with c_masc:
            components.html(
                render_inspetor_caramelo_html(humor="foco", tamanho=160),
                height=172,
            )
        with c_txt:
            st.markdown(
                """
                <div class="login-box">
                    <div class="hero-title">🛡️ Delegacia do XP — Operação PC-SP</div>
                    <p style="color:#CBD5E1; margin:0.55rem 0 0 0; font-size:0.93rem;">
                        Entre na sua conta para sincronizar seu <strong>XP, ofensiva, sessões e questões</strong>
                        entre o celular, casa e trabalho com proteção por senha.
                    </p>
                </div>
                """,
                unsafe_allow_html=True,
            )

        tab_entrar, tab_criar = st.tabs(["🔑 Entrar", "🆕 Primeiro Acesso (Criar Conta)"])

        with tab_entrar:
            with st.form("form_login_supabase"):
                email_in = st.text_input("E-mail", placeholder="seuemail@exemplo.com")
                senha_in = st.text_input("Senha", type="password", placeholder="Sua senha")
                btn_entrar = st.form_submit_button("Entrar na Delegacia", type="primary", width="stretch")
                if btn_entrar:
                    email_norm = email_in.strip().lower()
                    if not email_norm or not senha_in:
                        st.error("Preencha e-mail e senha para entrar.")
                    elif allowed_email and email_norm != allowed_email:
                        st.error("Este e-mail não está autorizado neste aplicativo privado.")
                    else:
                        try:
                            sessao = sb.sign_in(sb_url, sb_key, email_norm, senha_in)
                            st.session_state["cloud_session"] = sessao
                            st.rerun()
                        except sb.SupabaseError as exc:
                            st.error(str(exc))

        with tab_criar:
            st.caption("Crie sua conta gratuita uma única vez (senha com pelo menos 6 caracteres).")
            with st.form("form_signup_supabase"):
                email_up = st.text_input("E-mail para cadastro", placeholder="seuemail@exemplo.com")
                senha_up = st.text_input("Criar senha", type="password", placeholder="Mínimo 6 caracteres")
                senha_up2 = st.text_input("Confirmar senha", type="password", placeholder="Repita a senha")
                btn_criar = st.form_submit_button("Criar minha conta", type="primary", width="stretch")
                if btn_criar:
                    email_norm = email_up.strip().lower()
                    if not email_norm or not senha_up:
                        st.error("Preencha e-mail e senha.")
                    elif len(senha_up) < 6:
                        st.error("A senha precisa ter pelo menos 6 caracteres.")
                    elif senha_up != senha_up2:
                        st.error("As senhas digitadas não conferem.")
                    elif allowed_email and email_norm != allowed_email:
                        st.error("Este e-mail não está autorizado para cadastro neste aplicativo.")
                    else:
                        try:
                            res = sb.sign_up(sb_url, sb_key, email_norm, senha_up)
                            if res.get("session"):
                                st.session_state["cloud_session"] = res["session"]
                                st.rerun()
                            else:
                                st.success(
                                    "Conta criada! Confira seu e-mail (inclusive a caixa de spam), "
                                    "clique no link de confirmação do Supabase e depois faça login na aba **Entrar**."
                                )
                        except sb.SupabaseError as exc:
                            st.error(str(exc))


def _init_timer_state() -> None:
    defaults = {
        "timer_status": "idle",  # idle | running | paused | finished
        "timer_total_seconds": 50 * 60,
        "timer_remaining_seconds": 50 * 60,
        "timer_end_mono": None,
        "timer_materia": db.MATERIAS_PCSP[0],
        "timer_duracao_min": 50,
        "timer_tipo": "Normal",
        "timer_saved": False,
        "mostrar_form_falha": False,
        "celebrar_xp": None,
    }
    for key, val in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = val


def _formatar_mm_ss(segundos: float) -> str:
    seg_int = max(0, int(round(segundos)))
    minutos, seg = divmod(seg_int, 60)
    return f"{minutos:02d}:{seg:02d}"


def _xp_sessao(duracao_min: int, tipo_sessao: str) -> int:
    mult = 2.0 if tipo_sessao == "Normal" else 1.5
    return int(round(duracao_min * mult))


def _salvar_sessao_atual_uma_vez(cloud: dict[str, Any] | None = None) -> None:
    if not st.session_state["timer_saved"]:
        dur = int(st.session_state["timer_duracao_min"])
        tipo = st.session_state["timer_tipo"]
        mat = st.session_state["timer_materia"]
        db.registrar_sessao(
            materia=mat,
            duracao_minutos=dur,
            tipo_sessao=tipo,
            concluida=True,
            cloud=cloud,
        )
        st.session_state["timer_saved"] = True
        st.session_state["celebrar_xp"] = (
            f"+{_xp_sessao(dur, tipo)} XP! Sessão de {mat} ({dur} min • {tipo}) concluída!"
        )


def _resetar_timer(duracao_min: int | None = None) -> None:
    minutos = duracao_min if duracao_min is not None else st.session_state["timer_duracao_min"]
    st.session_state["timer_status"] = "idle"
    st.session_state["timer_duracao_min"] = minutos
    st.session_state["timer_total_seconds"] = minutos * 60
    st.session_state["timer_remaining_seconds"] = minutos * 60
    st.session_state["timer_end_mono"] = None
    st.session_state["timer_saved"] = False


def render_game_hud(g: dict) -> None:
    """Renderiza o cabeçalho estilo jogo com o Inspetor Caramelo animado e barra de XP."""
    humor = "foco" if st.session_state.get("timer_status") == "running" else g["humor_mascote"]
    fala = (
        f"Silêncio na delegacia! Bloco de {st.session_state['timer_materia']} rodando — "
        "mantém o foco que esse XP já é nosso!"
        if st.session_state.get("timer_status") == "running"
        else g["fala_mascote"]
    )
    pct_xp = int(round(g["progresso_nivel"] * 100))

    col_mascote, col_hud = st.columns([0.23, 0.77], vertical_alignment="center")
    with col_mascote:
        components.html(
            render_inspetor_caramelo_html(humor=humor, tamanho=176),
            height=188,
        )

    with col_hud:
        prox_txt = (
            f"Faltam {g['xp_faltante']} XP para {g['proxima_patente']}"
            if g["xp_faltante"] > 0
            else "Patente Máxima Alcançada! ⭐"
        )
        st.markdown(
            f"""
            <div class="hud-banner">
                <div class="hero-title">🛡️ Delegacia do XP — Operação PC-SP</div>
                <div class="pill-row">
                    <span class="game-pill pill-rank">{g['icone_patente']} Nível {g['nivel']} • {g['patente']}</span>
                    <span class="game-pill pill-xp">⚡ {g['xp_total']:,} XP</span>
                    <span class="game-pill pill-streak">🔥 {g['streak']} {'dia' if g['streak'] == 1 else 'dias'} de ofensiva</span>
                    <span class="game-pill pill-medal">🏅 {g['medalhas_desbloqueadas']}/{g['total_medalhas']} medalhas</span>
                </div>
                <div class="xp-track">
                    <div class="xp-fill" style="width: {max(pct_xp, 3)}%;"></div>
                </div>
                <div class="xp-caption">
                    <span>Progresso da Patente ({pct_xp}%)</span>
                    <span>{prox_txt}</span>
                </div>
                <div class="speech-bubble">
                    <div class="speech-author">🐕 Inspetor Caramelo diz:</div>
                    {fala}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )


def render_dashboard(g: dict, cloud: dict[str, Any] | None = None) -> None:
    hoje = date.today()
    minutos_hoje = g["minutos_hoje"]
    streak = g["streak"]
    desempenho = db.obter_desempenho_materias(cloud=cloud)
    resumo_semanal = db.obter_resumo_semanal(hoje=hoje, cloud=cloud)
    recomendacoes = db.obter_recomendacoes_foco(hoje=hoje, cloud=cloud)
    falhas = db.listar_falhas_recentes(limite=6, cloud=cloud)

    total_questoes = sum(item["total_feitas"] for item in desempenho)
    total_acertos = sum(item["acertos"] for item in desempenho)
    taxa_geral = round((total_acertos / total_questoes) * 100.0, 1) if total_questoes else 0.0
    perc_meta = round((minutos_hoje / db.META_DIARIA_MINUTOS) * 100.0, 1)

    # Missões Diárias
    st.subheader("🗺️ Missões Diárias")
    q_cols = st.columns(3)
    for idx, missao in enumerate(g["missoes_diarias"]):
        done_cls = "quest-done" if missao["concluida"] else ""
        check = "✅" if missao["concluida"] else "⏳"
        with q_cols[idx]:
            st.markdown(
                f"""
                <div class="quest-card {done_cls}">
                    <div class="quest-head">
                        <span>{check} {missao['titulo']}</span>
                        <span class="quest-xp">{missao['recompensa']}</span>
                    </div>
                    <div class="quest-desc">{missao['meta_txt']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.progress(missao["progresso"])

    st.markdown("")
    c1, c2, c3, c4 = st.columns(4)
    c1.metric(
        "Progresso Hoje",
        f"{minutos_hoje} / {db.META_DIARIA_MINUTOS} min",
        f"{perc_meta:.0f}% da meta",
    )
    c2.metric(
        "Streak (Ofensiva)",
        f"🔥 {streak} {'dia' if streak == 1 else 'dias'}",
        "Zero Dias Zerados",
    )
    c3.metric(
        "Taxa de Acerto Geral",
        f"{taxa_geral:.1f}%" if total_questoes else "—",
        f"{total_acertos}/{total_questoes} acertos" if total_questoes else "Sem questões",
    )
    c4.metric(
        "Falhas Registradas",
        f"{len(falhas)}",
        "Radar comportamental",
    )

    st.progress(
        min(minutos_hoje / db.META_DIARIA_MINUTOS, 1.0),
        text=f"Meta diária ({db.META_DIARIA_MINUTOS} min / 4h): {minutos_hoje} min concluídos ({perc_meta:.1f}%)",
    )

    st.divider()
    col_esq, col_dir = st.columns([1.25, 1])

    with col_esq:
        st.subheader("Consistência nos Últimos 7 Dias")
        df_sem = pd.DataFrame(resumo_semanal)
        cores = [
            "#22C55E" if m >= db.META_DIARIA_MINUTOS else ("#38BDF8" if m > 0 else "#334155")
            for m in df_sem["minutos"]
        ]
        fig_sem = go.Figure()
        fig_sem.add_trace(
            go.Bar(
                x=df_sem["label"],
                y=df_sem["minutos"],
                marker_color=cores,
                text=[f"{m} min" if m > 0 else "0" for m in df_sem["minutos"]],
                textposition="outside",
                hovertemplate="<b>%{x}</b><br>Estudado: %{y} min<extra></extra>",
            )
        )
        fig_sem.add_hline(
            y=db.META_DIARIA_MINUTOS,
            line_dash="dash",
            line_color="#F59E0B",
            annotation_text=f"Meta ({db.META_DIARIA_MINUTOS} min)",
            annotation_position="top left",
        )
        max_y = max(db.META_DIARIA_MINUTOS + 40, int(df_sem["minutos"].max()) + 40)
        fig_sem.update_layout(
            template="plotly_dark",
            paper_bgcolor="rgba(0,0,0,0)",
            plot_bgcolor="rgba(0,0,0,0)",
            height=340,
            margin=dict(l=10, r=10, t=25, b=10),
            yaxis=dict(title="Minutos", range=[0, max_y], gridcolor="#1E293B"),
            xaxis=dict(title=""),
            showlegend=False,
        )
        st.plotly_chart(fig_sem, width="stretch")

    with col_dir:
        st.subheader("Taxa de Acerto por Matéria")
        if desempenho:
            df_mat = pd.DataFrame(desempenho)
            cores_mat = [
                "#22C55E" if t >= 80 else ("#F59E0B" if t >= 65 else "#EF4444")
                for t in df_mat["taxa_acerto"]
            ]
            fig_mat = go.Figure()
            fig_mat.add_trace(
                go.Bar(
                    x=df_mat["taxa_acerto"],
                    y=df_mat["materia"],
                    orientation="h",
                    marker_color=cores_mat,
                    text=[
                        f"{row['taxa_acerto']:.1f}% ({row['acertos']}/{row['total_feitas']})"
                        for _, row in df_mat.iterrows()
                    ],
                    textposition="auto",
                )
            )
            fig_mat.add_vline(
                x=80,
                line_dash="dot",
                line_color="#94A3B8",
                annotation_text="Alvo 80%",
                annotation_position="top right",
            )
            fig_mat.update_layout(
                template="plotly_dark",
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                height=340,
                margin=dict(l=10, r=15, t=25, b=10),
                xaxis=dict(title="Acerto (%)", range=[0, 108], gridcolor="#1E293B"),
                yaxis=dict(title=""),
                showlegend=False,
            )
            st.plotly_chart(fig_mat, width="stretch")
        else:
            st.info("Nenhuma questão lançada ainda. Use a aba **Questões & Matérias** para medir seu percentual por disciplina.")

    st.divider()
    st.subheader("🎯 Onde Focar Mais Hoje — Recomendações do Inspetor")
    st.caption(
        "Prioridade calculada automaticamente combinando seu percentual de acertos, minutos estudados nos últimos 7 dias e peso no edital da PC-SP."
    )

    top3 = recomendacoes[:3]
    rec_cols = st.columns(3)
    for idx, rec in enumerate(top3, start=1):
        border_cls = (
            "rec-high"
            if rec["score_prioridade"] >= 65
            else ("rec-med" if rec["score_prioridade"] >= 30 else "rec-low")
        )
        acerto_txt = f"{rec['taxa_acerto']:.1f}%" if rec["taxa_acerto"] is not None else "Sem questões"
        with rec_cols[idx - 1]:
            st.markdown(
                f"""
                <div class="rec-card {border_cls}">
                    <div class="rec-rank">#{idx} Prioridade • {rec['nivel']} ({rec['score_prioridade']:.0f}/100)</div>
                    <div class="rec-title">{rec['materia']}</div>
                    <div class="rec-stats">
                        Acerto: <strong>{acerto_txt}</strong> &nbsp;|&nbsp;
                        7 dias: <strong>{rec['minutos_7d']} min</strong> &nbsp;|&nbsp;
                        Peso: <strong>{rec['peso_label']}</strong>
                    </div>
                    <div class="rec-action">{rec['motivo_recomendacao']}</div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.markdown("")
    df_rec_plot = pd.DataFrame(recomendacoes).iloc[::-1]
    cores_rec = [
        "#EF4444" if s >= 65 else ("#F59E0B" if s >= 30 else "#22C55E")
        for s in df_rec_plot["score_prioridade"]
    ]
    custom_hover = []
    for _, row in df_rec_plot.iterrows():
        acerto_hover = (
            f"{row['taxa_acerto']:.1f}%" if pd.notna(row["taxa_acerto"]) else "Sem questões"
        )
        custom_hover.append(
            f"<b>{row['materia']}</b><br>"
            f"Urgência: {row['score_prioridade']:.0f}/100 ({row['nivel']})<br>"
            f"Acerto: {acerto_hover}<br>"
            f"Estudado (7d): {row['minutos_7d']} min | Peso edital: {row['peso_label']}<br>"
            f"Ação: {row['motivo_recomendacao']}"
        )
    fig_prio = go.Figure()
    fig_prio.add_trace(
        go.Bar(
            x=df_rec_plot["score_prioridade"],
            y=df_rec_plot["materia"],
            orientation="h",
            marker_color=cores_rec,
            text=[f"{s:.0f} pts" for s in df_rec_plot["score_prioridade"]],
            textposition="outside",
            hovertext=custom_hover,
            hoverinfo="text",
        )
    )
    fig_prio.add_vline(
        x=65,
        line_dash="dash",
        line_color="#EF4444",
        annotation_text="Zona Crítica (65+)",
        annotation_position="top right",
    )
    fig_prio.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        height=400,
        margin=dict(l=10, r=40, t=30, b=10),
        xaxis=dict(title="Índice de Urgência / Prioridade de Foco (0–100)", range=[0, 112], gridcolor="#1E293B"),
        yaxis=dict(title=""),
        showlegend=False,
    )
    st.plotly_chart(fig_prio, width="stretch")

    if falhas:
        st.subheader("Radar de Sabotagem (Últimas Falhas / Pulos)")
        df_falhas = pd.DataFrame(falhas)[["data", "motivo", "observacao"]]
        df_falhas.columns = ["Data", "Motivo", "Observação"]
        st.dataframe(df_falhas, width="stretch", hide_index=True)


def render_foco(cloud: dict[str, Any] | None = None) -> None:
    _init_timer_state()
    ativo = st.session_state["timer_status"] in ("running", "paused")

    st.subheader("⏱️ Missão de Foco — Ganhe XP e Proteja sua Ofensiva")
    col_m, col_t = st.columns([1.4, 1])

    with col_m:
        materia_sel = st.selectbox(
            "Matéria do Edital PC-SP",
            options=list(db.MATERIAS_PCSP),
            index=list(db.MATERIAS_PCSP).index(st.session_state["timer_materia"]),
            disabled=ativo,
        )

    opcoes_bloco = {
        "50 min — Foco Profundo (Normal • +100 XP)": (50, "Normal"),
        "20 min — Bloco Curto / Modo Resgate (+30 XP)": (20, "Modo Resgate"),
    }
    chave_atual = (
        "50 min — Foco Profundo (Normal • +100 XP)"
        if st.session_state["timer_duracao_min"] == 50
        else "20 min — Bloco Curto / Modo Resgate (+30 XP)"
    )

    with col_t:
        bloco_sel = st.radio(
            "Tempo & Recompensa",
            options=list(opcoes_bloco.keys()),
            index=list(opcoes_bloco.keys()).index(chave_atual),
            horizontal=False,
            disabled=ativo,
        )

    duracao_sel, tipo_sel = opcoes_bloco[bloco_sel]
    if not ativo:
        st.session_state["timer_materia"] = materia_sel
        if (
            duracao_sel != st.session_state["timer_duracao_min"]
            or tipo_sel != st.session_state["timer_tipo"]
        ):
            st.session_state["timer_tipo"] = tipo_sel
            _resetar_timer(duracao_sel)

    @st.fragment(run_every=1)
    def _timer_display() -> None:
        status = st.session_state["timer_status"]
        total_sec = st.session_state["timer_total_seconds"]

        if status == "running" and st.session_state["timer_end_mono"] is not None:
            restante = st.session_state["timer_end_mono"] - time.monotonic()
            if restante <= 0:
                st.session_state["timer_remaining_seconds"] = 0
                st.session_state["timer_status"] = "finished"
                st.session_state["timer_end_mono"] = None
                _salvar_sessao_atual_uma_vez(cloud=cloud)
                status = "finished"
                restante = 0
            else:
                st.session_state["timer_remaining_seconds"] = restante
        else:
            restante = st.session_state["timer_remaining_seconds"]

        progresso = 1.0 - (restante / total_sec) if total_sec > 0 else 1.0
        progresso = min(max(progresso, 0.0), 1.0)
        badge_cls = "badge-normal" if st.session_state["timer_tipo"] == "Normal" else "badge-resgate"
        running_cls = "timer-running" if status == "running" else ""
        xp_recompensa = _xp_sessao(st.session_state["timer_duracao_min"], st.session_state["timer_tipo"])
        status_label = {
            "idle": "Pronto para iniciar a missão",
            "running": "Em andamento — Inspetor Caramelo está de olho!",
            "paused": "Pausado — retome assim que puder",
            "finished": f"Missão cumprida! +{xp_recompensa} XP creditados!",
        }[status]

        st.markdown(
            f"""
            <div class="timer-card {running_cls}">
                <div class="timer-badge {badge_cls}">
                    {st.session_state['timer_tipo']} • {st.session_state['timer_duracao_min']} min • +{xp_recompensa} XP
                </div>
                <div class="timer-digits">{_formatar_mm_ss(restante)}</div>
                <div class="timer-meta">
                    <strong>{st.session_state['timer_materia']}</strong> — {status_label}
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )
        st.progress(progresso)

        if status == "finished":
            st.success(
                f"🎉 Missão concluída e salva no banco: **{st.session_state['timer_materia']}** "
                f"({st.session_state['timer_duracao_min']} min • {st.session_state['timer_tipo']} • **+{xp_recompensa} XP**)."
            )

    _timer_display()

    b1, b2, b3, b4 = st.columns(4)
    status_atual = st.session_state["timer_status"]

    with b1:
        if status_atual in ("idle", "finished"):
            if st.button("▶ Iniciar Missão", type="primary", width="stretch"):
                _resetar_timer(duracao_sel)
                st.session_state["timer_tipo"] = tipo_sel
                st.session_state["timer_status"] = "running"
                st.session_state["timer_end_mono"] = (
                    time.monotonic() + st.session_state["timer_remaining_seconds"]
                )
                st.session_state["mostrar_form_falha"] = False
                st.rerun()
        elif status_atual == "running":
            if st.button("⏸ Pausar", width="stretch"):
                restante = max(0.0, st.session_state["timer_end_mono"] - time.monotonic())
                st.session_state["timer_remaining_seconds"] = restante
                st.session_state["timer_end_mono"] = None
                st.session_state["timer_status"] = "paused"
                st.rerun()
        elif status_atual == "paused":
            if st.button("▶ Retomar", type="primary", width="stretch"):
                st.session_state["timer_status"] = "running"
                st.session_state["timer_end_mono"] = (
                    time.monotonic() + st.session_state["timer_remaining_seconds"]
                )
                st.rerun()

    with b2:
        if st.button(
            "✅ Concluir e Resgatar XP",
            width="stretch",
            disabled=(status_atual == "finished"),
        ):
            st.session_state["timer_remaining_seconds"] = 0
            st.session_state["timer_end_mono"] = None
            st.session_state["timer_status"] = "finished"
            _salvar_sessao_atual_uma_vez(cloud=cloud)
            st.rerun()

    with b3:
        if st.button("↺ Resetar", width="stretch"):
            _resetar_timer(duracao_sel)
            st.rerun()

    with b4:
        if st.button("⚠️ Registrar Falha / Pular", width="stretch"):
            st.session_state["mostrar_form_falha"] = not st.session_state["mostrar_form_falha"]

    if st.session_state["mostrar_form_falha"]:
        st.markdown("---")
        with st.form("form_falha", clear_on_submit=True):
            st.markdown("#### ⚠️ Registrar Falha / Pular Sessão")
            st.caption(
                "O Inspetor Caramelo não julga — mas exige honestidade! Registrar o gatilho real desbloqueia a medalha Mente Blindada."
            )
            motivo = st.selectbox(
                "Motivo obrigatório *",
                options=["Selecione um motivo...", *db.MOTIVOS_FALHA],
            )
            observacao = st.text_input(
                "Observação (opcional)",
                placeholder="Ex.: Abri o celular na metade do bloco / cheguei exausto do trabalho",
            )
            enviou_falha = st.form_submit_button("Confirmar Registro de Falha", type="primary")
            if enviou_falha:
                if motivo == "Selecione um motivo...":
                    st.error("Selecione um motivo válido antes de registrar a falha.")
                else:
                    db.registrar_falha(motivo=motivo, observacao=observacao, cloud=cloud)
                    _resetar_timer(duracao_sel)
                    st.session_state["mostrar_form_falha"] = False
                    st.toast(f"Falha registrada ({motivo}). Tente um Modo Resgate de 20 min!", icon="🐕")
                    st.rerun()

    st.divider()
    st.subheader("Últimas Sessões Concluídas")
    sessoes = db.listar_sessoes_recentes(limite=8, cloud=cloud)
    if sessoes:
        df_s = pd.DataFrame(sessoes)[["data", "materia", "duracao_minutos", "tipo_sessao"]]
        df_s.columns = ["Data", "Matéria", "Duração (min)", "Tipo"]
        st.dataframe(df_s, width="stretch", hide_index=True)
    else:
        st.caption("Nenhuma sessão registrada ainda. Inicie sua primeira missão acima!")


def render_questoes(cloud: dict[str, Any] | None = None) -> None:
    st.subheader("📝 Lançamento Rápido de Questões (+2 XP/questão +3 XP/acerto)")

    with st.form("form_questoes", clear_on_submit=True):
        c1, c2, c3, c4 = st.columns([1.6, 1, 1, 1])
        with c1:
            materia = st.selectbox("Matéria", options=list(db.MATERIAS_PCSP))
        with c2:
            total_feitas = st.number_input("Total feitas", min_value=1, max_value=500, value=20, step=1)
        with c3:
            acertos = st.number_input("Acertos", min_value=0, max_value=500, value=16, step=1)
        with c4:
            data_bloco = st.date_input("Data", value=date.today())

        salvar = st.form_submit_button("Salvar Bloco e Somar XP", type="primary")
        if salvar:
            if acertos > total_feitas:
                st.error("O número de acertos não pode ser maior que o total de questões feitas.")
            else:
                db.registrar_questoes(
                    materia=materia,
                    total_feitas=int(total_feitas),
                    acertos=int(acertos),
                    data=data_bloco.isoformat(),
                    cloud=cloud,
                )
                perc = round((acertos / total_feitas) * 100.0, 1)
                xp_ganho = int(total_feitas) * 2 + int(acertos) * 3
                st.toast(f"⚡ +{xp_ganho} XP! {materia}: {perc:.1f}% de acerto!", icon="🎯")
                if perc >= 80.0:
                    st.balloons()
                st.success(
                    f"Bloco salvo: **{materia}** — {acertos}/{total_feitas} (**{perc:.1f}%**) • **+{xp_ganho} XP**."
                )

    st.divider()
    desempenho = db.obter_desempenho_materias(cloud=cloud)
    col_resumo, col_hist = st.columns([1, 1.2])

    with col_resumo:
        st.subheader("Desempenho Acumulado por Matéria")
        if desempenho:
            df_des = pd.DataFrame(desempenho)[
                ["materia", "total_feitas", "acertos", "erros", "taxa_acerto"]
            ]
            df_des.columns = ["Matéria", "Feitas", "Acertos", "Erros", "Acerto (%)"]
            st.dataframe(
                df_des,
                width="stretch",
                hide_index=True,
                column_config={
                    "Acerto (%)": st.column_config.ProgressColumn(
                        "Acerto (%)",
                        format="%.1f%%",
                        min_value=0,
                        max_value=100,
                    )
                },
            )
        else:
            st.info("Lance seu primeiro bloco de questões para ver o ranking de desempenho.")

    with col_hist:
        st.subheader("Histórico Recente de Blocos")
        recentes = db.listar_questoes_recentes(limite=15, cloud=cloud)
        if recentes:
            df_rec = pd.DataFrame(recentes)[
                ["data", "materia", "total_feitas", "acertos", "taxa_acerto"]
            ]
            df_rec.columns = ["Data", "Matéria", "Feitas", "Acertos", "Acerto (%)"]
            st.dataframe(df_rec, width="stretch", hide_index=True)
        else:
            st.caption("Nenhum bloco registrado ainda.")


def render_conquistas(g: dict) -> None:
    st.subheader(
        f"🏆 Sala de Troféus & Medalhas ({g['medalhas_desbloqueadas']}/{g['total_medalhas']} desbloqueadas)"
    )

    medalhas = g["medalhas"]
    for linha in range(0, len(medalhas), 4):
        cols = st.columns(4)
        for idx, med in enumerate(medalhas[linha : linha + 4]):
            cls = "medal-unlocked" if med["desbloqueada"] else "medal-locked"
            tag_cls = "tag-ok" if med["desbloqueada"] else "tag-lock"
            tag_txt = "DESBLOQUEADA" if med["desbloqueada"] else "🔒 BLOQUEADA"
            with cols[idx]:
                st.markdown(
                    f"""
                    <div class="medal-card {cls}">
                        <div class="medal-icon">{med['icone']}</div>
                        <div class="medal-name">{med['titulo']}</div>
                        <div class="medal-desc">{med['descricao']}</div>
                        <span class="medal-tag {tag_cls}">{tag_txt}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
        st.markdown("")

    st.divider()
    st.subheader("🎖️ Trilha de Patentes — Carreira PC-SP")
    linhas_patentes = []
    for niv, xp_min, nome, icone in db.PATENTES_PCSP:
        if g["nivel"] > niv:
            status = "✅ Conquistada"
        elif g["nivel"] == niv:
            status = "⭐ Patente Atual"
        else:
            status = f"🔒 Faltam {xp_min - g['xp_total']} XP"
        linhas_patentes.append(
            {
                "Nível": f"Nível {niv}",
                "Patente": f"{icone} {nome}",
                "XP Necessário": f"{xp_min:,} XP",
                "Status": status,
            }
        )
    st.dataframe(pd.DataFrame(linhas_patentes), width="stretch", hide_index=True)


def main() -> None:
    st.markdown(CUSTOM_CSS, unsafe_allow_html=True)

    sb_cfg = _obter_config_supabase()
    cloud: dict[str, Any] | None = None
    if sb_cfg is not None:
        sb_url, sb_key, allowed_email = sb_cfg
        cloud = st.session_state.get("cloud_session")
        if not cloud:
            _render_tela_login_nuvem(sb_url, sb_key, allowed_email)
            return

    db.init_db(cloud=cloud)
    _init_timer_state()

    # Celebração imediata após concluir sessão (balloons + toast)
    if st.session_state.get("celebrar_xp"):
        st.balloons()
        st.toast(st.session_state["celebrar_xp"], icon="🎉")
        st.session_state["celebrar_xp"] = None

    if st.session_state.get("aviso_limpeza"):
        st.toast(st.session_state["aviso_limpeza"], icon="🗑️")
        st.session_state["aviso_limpeza"] = None
        st.session_state["confirmar_limpeza_dados"] = False

    if cloud is not None:
        c_info, c_sair = st.columns([0.84, 0.16], vertical_alignment="center")
        with c_info:
            st.markdown(
                f'<div class="cloud-bar"><span>☁️ <strong>Sincronizado na nuvem</strong> • '
                f'{cloud.get("user_email", "")}</span><span>📱 Celular + PC</span></div>',
                unsafe_allow_html=True,
            )
        with c_sair:
            if st.button("🚪 Sair", width="stretch", key="btn_logout_nuvem"):
                sb.sign_out(cloud)
                st.session_state.pop("cloud_session", None)
                st.rerun()

    try:
        gamificacao = db.obter_gamificacao(cloud=cloud)
    except sb.SupabaseError as exc:
        if exc.status_code == 401 and cloud is not None:
            st.session_state.pop("cloud_session", None)
            st.warning("Sua sessão expirou. Entre novamente para continuar.")
            st.rerun()
        st.error(f"Erro ao sincronizar com a nuvem: {exc}")
        return

    render_game_hud(gamificacao)

    tab_dash, tab_foco, tab_questoes, tab_conquistas = st.tabs(
        [
            "📊 Dashboard & Missões",
            "⏱️ Foco (Timer)",
            "📝 Questões & Matérias",
            "🏆 Conquistas & Patentes",
        ]
    )

    with tab_dash:
        render_dashboard(gamificacao, cloud=cloud)

    with tab_foco:
        render_foco(cloud=cloud)

    with tab_questoes:
        render_questoes(cloud=cloud)

    with tab_conquistas:
        render_conquistas(gamificacao)

    st.divider()
    origem_dados = "na sua conta da nuvem (Supabase)" if cloud is not None else "no banco local (`estudos.db`)"
    with st.expander("⚙️ Gerenciar Dados (Zerar aplicativo)"):
        st.warning(
            "Atenção: esta ação apaga **permanentemente** todas as sessões de estudo, "
            f"blocos de questões, motivos de falha, XP, patentes e medalhas armazenados {origem_dados}."
        )
        confirmar_limpeza = st.checkbox(
            "Confirmo que desejo limpar todos os dados e recomeçar do zero",
            key="confirmar_limpeza_dados",
        )
        if st.button(
            "🗑️ Limpar todos os dados",
            type="primary",
            disabled=not confirmar_limpeza,
            key="btn_limpar_todos_dados",
        ):
            removidos = db.limpar_todos_dados(cloud=cloud)
            _resetar_timer(50)
            st.session_state["timer_tipo"] = "Normal"
            st.session_state["mostrar_form_falha"] = False
            total_apagado = sum(removidos.values())
            st.session_state["aviso_limpeza"] = (
                f"Dados zerados! {total_apagado} registro(s) removido(s) "
                f"({removidos['sessoes']} sessões, {removidos['questoes']} blocos de questões, "
                f"{removidos['motivos_falha']} falhas)."
            )
            st.rerun()


if __name__ == "__main__":
    main()
