# 🛡️ Delegacia do XP — Operação PC-SP

Aplicativo web gamificado de foco, constância e desempenho em questões para concursos da **Polícia Civil de São Paulo (Investigador e Escrivão)**.

## Recursos
- **Mascote 3D interativo (Inspetor Caramelo)** com humor dinâmico (`feliz`, `foco`, `alerta`)
- **Sistema de XP, Patentes PC-SP, 8 Medalhas e Missões Diárias**
- **Timer de Foco** (50 min Foco Profundo / 20 min Modo Resgate) + Radar de Falhas
- **Recomendações de Foco (0–100)** cruzando acerto, negligência em 7 dias e peso no edital Vunesp
- **Sincronização na nuvem (Supabase Auth + RLS)** para celular e computador, com fallback automático para SQLite local

## Deploy no Streamlit Community Cloud
1. Conecte este repositório em [share.streamlit.io](https://share.streamlit.io).
2. Defina o arquivo principal como `app.py`.
3. Em **Advanced settings → Secrets**, adicione:

```toml
SUPABASE_URL = "https://SEU-PROJETO.supabase.co"
SUPABASE_PUBLISHABLE_KEY = "sb_publishable_..."
```
