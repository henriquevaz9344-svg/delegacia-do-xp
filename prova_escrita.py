"""Treino de Prova Escrita / Discursiva no estilo Vunesp para PC-SP (Investigador e Escrivão)."""

from __future__ import annotations

from typing import Any

QUESTOES_DISCURSIVAS: tuple[dict[str, Any], ...] = (
    {
        "id": "disc_dp_01",
        "materia": "Direito Penal",
        "cargo": "Investigador / Escrivão",
        "tempo_min": 25,
        "titulo": "Peculato-desvio vs. Concussão e Corrupção Passiva",
        "enunciado": (
            "Durante investigação preliminar, apurou-se que um servidor público estadual, valendo-se das "
            "facilidades do cargo, exigiu de um cidadão o pagamento de vantagem indevida em dinheiro para não "
            "lavrar determinado auto administrativo. Em outro episódio, o mesmo servidor apropriou-se de um "
            "notebook pertencente à repartição pública, do qual tinha a posse em razão do cargo.\n\n"
            "Responda de forma fundamentada:\n"
            "a) Quais crimes foram praticados em cada episódio e quais os respectivos dispositivos do Código Penal?\n"
            "b) Há diferença entre 'exigir' e 'solicitar' vantagem indevida para fins de tipificação penal?"
        ),
        "espelho_correcao": (
            "a) No primeiro episódio, o servidor praticou o crime de **concussão** (art. 316 do Código Penal), "
            "pois o núcleo típico é *exigir* vantagem indevida, ainda que fora da função ou antes de assumi-la, "
            "mas em razão dela. No segundo episódio, praticou **peculato-apropriação** (art. 312, caput, 1ª parte, do CP), "
            "caracterizado pela apropriação de bem móvel público de que tem a posse em razão do cargo.\n"
            "b) Sim. Na concussão (art. 316 do CP), o verbo é **exigir** (imposição, coação moral); na corrupção "
            "passiva (art. 317 do CP), os verbos são **solicitar** (pedir), **receber** ou **aceitar promessa** de "
            "vantagem indevida."
        ),
        "criterios": (
            ("Identificou concussão (art. 316 do CP) no primeiro fato", 25),
            ("Identificou peculato-apropriação (art. 312, caput, do CP) no segundo fato", 25),
            ("Diferenciou corretamente 'exigir' (concussão) de 'solicitar' (corrupção passiva, art. 317)", 30),
            ("Redação objetiva, clara e com terminologia jurídica adequada", 20),
        ),
    },
    {
        "id": "disc_dpp_01",
        "materia": "Direito Processual Penal",
        "cargo": "Escrivão / Investigador",
        "tempo_min": 25,
        "titulo": "Inquérito Policial: Características e Prazos",
        "enunciado": (
            "Determinado Delegado de Polícia instaurou Inquérito Policial mediante portaria para apurar crime de "
            "furto qualificado. Após 15 dias, o investigado foi preso preventivamente. O advogado do indiciado "
            "requereu acesso aos autos e pediu o arquivamento direto pelo Delegado alegando atipicidade.\n\n"
            "Responda:\n"
            "a) O Delegado de Polícia pode arquivar o inquérito policial por atipicidade? Fundamente.\n"
            "b) Qual o prazo legal para conclusão do inquérito com o investigado preso no CPP (regra geral)?\n"
            "c) O advogado tem direito de acesso aos autos do inquérito policial? Há alguma restrição?"
        ),
        "espelho_correcao": (
            "a) **Não.** Conforme o art. 17 do CPP, a autoridade policial não poderá mandar arquivar autos de "
            "inquérito (princípio da indisponibilidade).\n"
            "b) A regra geral do art. 10 do CPP estabelece o prazo de **10 dias** para conclusão do inquérito "
            "quando o indiciado estiver preso (contados da execução da ordem de prisão), ou 30 dias se solto.\n"
            "c) **Sim**, conforme a Súmula Vinculante nº 14 do STF, é direito do defensor, no interesse do "
            "representado, ter acesso amplo aos elementos de prova já documentados nos autos que digam respeito "
            "ao direito de defesa — ressalvadas as diligências em andamento ainda não documentadas."
        ),
        "criterios": (
            ("Afirmou impossibilidade de arquivamento pelo Delegado (art. 17 do CPP)", 30),
            ("Indicou o prazo regra de 10 dias para indiciado preso (art. 10 do CPP)", 25),
            ("Aplicou a Súmula Vinculante 14 do STF (acesso ao já documentado vs. diligências em curso)", 30),
            ("Coesão, clareza e norma culta", 15),
        ),
    },
    {
        "id": "disc_dpp_02",
        "materia": "Direito Processual Penal",
        "cargo": "Investigador",
        "tempo_min": 25,
        "titulo": "Cadeia de Custódia e Prova Ilícita",
        "enunciado": (
            "Em local de crime, policiais civis arrecadaram um aparelho celular sem o devido lacre numerado e sem "
            "o registro da movimentação do vestígio, entregando-o diretamente para análise informal.\n\n"
            "Discorra sobre:\n"
            "a) O conceito legal de cadeia de custódia no CPP.\n"
            "b) A diferença entre prova ilícita e prova ilegítima.\n"
            "c) As consequências processuais da quebra da cadeia de custódia segundo a jurisprudência atual."
        ),
        "espelho_correcao": (
            "a) Nos termos do art. 158-A do CPP, cadeia de custódia é o conjunto de todos os procedimentos "
            "utilizados para manter e documentar a história cronológica do vestígio coletado em locais ou "
            "em vítimas de crimes, para rastrear sua posse e manuseio desde o reconhecimento até o descarte.\n"
            "b) **Prova ilícita** viola norma de direito material/constitucional (ex.: interceptação sem ordem "
            "judicial), gerando desentranhamento (art. 157 do CPP). **Prova ilegítima** viola norma processual "
            "(regra procedimental).\n"
            "c) A quebra da cadeia de custódia não gera nulidade automática em todos os casos, mas exige rigoroso "
            "exame da confiabilidade/autenticidade do vestígio pelo juiz, podendo levar à inadmissibilidade ou "
            "perda do valor probatório quando comprometer a higidez da prova."
        ),
        "criterios": (
            ("Definiu cadeia de custódia conforme art. 158-A do CPP", 30),
            ("Distinguiu prova ilícita (direito material) de prova ilegítima (direito processual)", 30),
            ("Explicou os efeitos da quebra da cadeia de custódia na confiabilidade/valoração da prova", 25),
            ("Estruturação lógica e clareza", 15),
        ),
    },
    {
        "id": "disc_dc_01",
        "materia": "Direito Constitucional",
        "cargo": "Investigador / Escrivão",
        "tempo_min": 20,
        "titulo": "Inviolabilidade de Domicílio e Flagrante Delito",
        "enunciado": (
            "Com base no art. 5º, XI, da Constituição Federal e na jurisprudência dos tribunais superiores, "
            "explique:\n"
            "a) Quais são as exceções constitucionais à inviolabilidade do domicílio durante a noite e durante o dia?\n"
            "b) O que se exige para o ingresso forçado em residência sem mandado judicial sob a alegação de "
            "flagrante de crime permanente (ex.: tráfico de drogas)?"
        ),
        "espelho_correcao": (
            "a) A casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, "
            "salvo: **a qualquer hora (dia ou noite)** em caso de flagrante delito, desastre, ou para prestar socorro; "
            "e **durante o dia**, por determinação judicial (art. 5º, XI, da CF/88).\n"
            "b) Segundo o STF (Tema 280) e STJ, o ingresso forçado sem mandado exige **fundadas razões** prévias, "
            "devidamente justificadas a posteriori, que indiquem a ocorrência de situação de flagrante delito no "
            "interior da residência — não bastando denúncia anônima isolada ou mera intuição policial."
        ),
        "criterios": (
            ("Listou todas as hipóteses do art. 5º, XI (flagrante, desastre, socorro a qualquer hora; ordem judicial de dia)", 35),
            ("Explicou a exigência de fundadas razões prévias (Tema 280 STF) em crimes permanentes", 35),
            ("Mencionou que denúncia anônima isolada ou mera intuição não legitima a entrada", 15),
            ("Clareza e precisão gramatical", 15),
        ),
    },
    {
        "id": "disc_da_01",
        "materia": "Direito Administrativo",
        "cargo": "Investigador / Escrivão",
        "tempo_min": 25,
        "titulo": "Poder de Polícia e Responsabilidade Civil do Estado",
        "enunciado": (
            "Durante uma operação de fiscalização administrativa, um agente público, no exercício de suas funções, "
            "causou dano material injusto ao veículo de um particular por manobra imprudente.\n\n"
            "Responda:\n"
            "a) Qual a teoria da responsabilidade civil aplicável ao Estado neste caso e onde está prevista na CF/88?\n"
            "b) O Estado responde objetivamente ou subjetivamente? E como ocorre a ação regressiva contra o agente?\n"
            "c) Quais são os atributos típicos do Poder de Polícia?"
        ),
        "espelho_correcao": (
            "a) Aplica-se a **Teoria do Risco Administrativo** (responsabilidade civil objetiva por ato comissivo), "
            "prevista no art. 37, § 6º, da CF/88.\n"
            "b) O Estado responde **objetivamente** perante a vítima (basta comprovar conduta, dano e nexo causal, "
            "dispensada a prova de culpa/dolo). Já na **ação regressiva** contra o agente causador do dano, a "
            "responsabilidade é **subjetiva**, exigindo comprovação de dolo ou culpa.\n"
            "c) Os atributos do Poder de Polícia são: **Discricionariedade**, **Autoexecutoriedade** e **Coercibilidade** (DAC)."
        ),
        "criterios": (
            ("Citou Teoria do Risco Administrativo e art. 37, § 6º, da CF/88", 30),
            ("Diferenciou responsabilidade objetiva do Estado vs. subjetiva na regressiva do agente", 35),
            ("Listou os atributos do Poder de Polícia (Discricionariedade, Autoexecutoriedade, Coercibilidade)", 25),
            ("Boa apresentação e objetividade", 10),
        ),
    },
    {
        "id": "disc_crim_01",
        "materia": "Criminologia",
        "cargo": "Investigador / Escrivão",
        "tempo_min": 20,
        "titulo": "Vitimização e Modelos de Prevenção Criminal",
        "enunciado": (
            "No âmbito da Criminologia moderna e da Vitimologia, responda de modo objetivo:\n"
            "a) Diferencie vitimização primária, secundária (sobrevitimização) e terciária.\n"
            "b) Diferencie prevenção primária, secundária e terciária da infração penal, indicando em qual delas "
            "atua primordialmente a ação policial."
        ),
        "espelho_correcao": (
            "a) **Vitimização primária**: dano direto sofrido pela vítima em decorrência do crime. "
            "**Vitimização secundária (sobrevitimização)**: sofrimento adicional causado pelas instâncias formais "
            "de controle (polícia, MP, Judiciário) durante o atendimento/processo. **Vitimização terciária**: "
            "abandono, estigmatização ou falta de amparo pela família, sociedade e Estado.\n"
            "b) **Prevenção primária**: ataca as raízes sociais (educação, saúde, emprego — médio/longo prazo). "
            "**Prevenção secundária**: atua onde e quando o crime se manifesta, sobre grupos/locais vulneráveis "
            "(atuação policial ostensiva/investigativa de curto prazo). **Prevenção terciária**: voltada ao condenado "
            "para evitar reincidência (ressocialização)."
        ),
        "criterios": (
            ("Definiu corretamente vitimização primária, secundária e terciária", 40),
            ("Diferenciou prevenção primária, secundária e terciária", 35),
            ("Associou a ação policial primordialmente à prevenção secundária", 15),
            ("Clareza e objetividade", 10),
        ),
        "palavras_chave": ("primária", "secundária", "terciária", "sobrevitimização", "policial"),
    },
    {
        "id": "disc_le_01",
        "materia": "Legislação Especial",
        "cargo": "Investigador / Escrivão",
        "tempo_min": 25,
        "titulo": "Lei de Abuso de Autoridade e Prerrogativas",
        "enunciado": (
            "Durante diligência policial, um agente determinou o cumprimento de mandado de busca e apreensão "
            "domiciliar às 22h30, sem consentimento do morador e sem situação de flagrante, justificando a "
            "medida apenas por 'conveniência operacional'.\n\n"
            "Responda:\n"
            "a) A conduta pode configurar crime na Lei nº 13.869/2019 (Abuso de Autoridade)? Qual elemento "
            "subjetivo específico é exigido pela lei?\n"
            "b) A divergência na interpretação de lei configura abuso de autoridade?"
        ),
        "espelho_correcao": (
            "a) **Sim.** Nos termos do art. 22, § 1º, III, da Lei nº 13.869/2019, cumprir mandado de busca e "
            "apreensão domiciliar após as 21h ou antes das 5h configura crime de abuso de autoridade, desde que "
            "presente o **dolo específico** previsto no art. 1º, § 1º (finalidade de prejudicar outrem, beneficiar "
            "a si mesmo ou a terceiro, ou agir por mero capricho ou satisfação pessoal).\n"
            "b) **Não.** Conforme o art. 1º, § 2º, da Lei nº 13.869/2019, a divergência na interpretação de lei "
            "ou na avaliação de fatos e provas não configura abuso de autoridade."
        ),
        "criterios": (
            ("Identificou o limite horário legal (após 21h ou antes das 5h — art. 22, § 1º, III)", 35),
            ("Explicou a exigência de dolo específico (art. 1º, § 1º)", 35),
            ("Afastou abuso na mera divergência interpretativa (art. 1º, § 2º)", 20),
            ("Redação clara e objetiva", 10),
        ),
        "palavras_chave": ("13.869", "21h", "5h", "dolo", "capricho", "divergência"),
    },
    {
        "id": "disc_est_01",
        "materia": "Estatuto PC-SP / Lei 10.261",
        "cargo": "Escrivão / Investigador",
        "tempo_min": 20,
        "titulo": "Penalidades Disciplinares e Prescrição (Lei nº 10.261/68)",
        "enunciado": (
            "Um servidor público estadual da Polícia Civil foi alvo de apuração disciplinar por falta grave "
            "praticada há 3 anos, também prevista como crime cuja pena máxima prescreve em 8 anos.\n\n"
            "Responda:\n"
            "a) Quais são as penalidades disciplinares previstas na Lei nº 10.261/68?\n"
            "b) A pretensão punitiva disciplinar está prescrita neste caso? Fundamente."
        ),
        "espelho_correcao": (
            "a) Nos termos do art. 251 da Lei nº 10.261/68, são penalidades disciplinares: **repreensão**, "
            "**suspensão**, **multa**, **demissão**, **demissão a bem do serviço público** e **cassação de "
            "aposentadoria ou disponibilidade**.\n"
            "b) **Não está prescrita.** Embora o prazo geral para falta sujeita à demissão seja de 5 anos "
            "(art. 261, II), o § 1º do art. 261 dispõe que a falta prevista na lei penal como crime prescreve "
            "juntamente com este (8 anos)."
        ),
        "criterios": (
            ("Listou as penalidades do art. 251 da Lei 10.261/68", 35),
            ("Indicou que NÃO prescreveu e citou o prazo geral de 5 anos vs. prazo da lei penal (8 anos)", 50),
            ("Clareza e precisão", 15),
        ),
        "palavras_chave": ("repreensão", "suspensão", "demissão", "5 anos", "crime", "prescreve"),
    },
)


def listar_discursivas() -> list[dict[str, Any]]:
    return list(QUESTOES_DISCURSIVAS)


def analisar_palavras_chave_resposta(
    questao: dict[str, Any],
    texto_resposta: str,
) -> dict[str, Any]:
    """Verifica automaticamente quais termos-chave jurídicos apareceram na resposta do aluno."""
    chaves = tuple(questao.get("palavras_chave") or ())
    if not chaves:
        titulo_palavras = [w.strip(".,:;()") for w in questao.get("espelho_correcao", "").split() if len(w) >= 6]
        chaves = tuple(dict.fromkeys(titulo_palavras[:6]))
    txt = (texto_resposta or "").lower()
    encontradas = [c for c in chaves if c.lower() in txt]
    faltantes = [c for c in chaves if c.lower() not in txt]
    perc = round((len(encontradas) / len(chaves)) * 100.0, 1) if chaves else 0.0
    return {
        "encontradas": encontradas,
        "faltantes": faltantes,
        "percentual_termos": perc,
    }


def calcular_nota_discursiva(
    questao: dict[str, Any],
    criterios_marcados: list[bool],
) -> dict[str, Any]:
    """Calcula a pontuação (0-100) e XP ganho na autoavaliação da prova escrita."""
    criterios = questao.get("criterios", ())
    nota = 0
    for idx, (_, peso) in enumerate(criterios):
        if idx < len(criterios_marcados) and criterios_marcados[idx]:
            nota += int(peso)
    nota = min(100, max(0, nota))
    xp = 20 + int(round(nota * 0.5))
    moedas = 8 + (nota // 20)
    return {
        "nota": nota,
        "aprovado": nota >= 60,
        "xp": xp,
        "moedas": moedas,
    }
