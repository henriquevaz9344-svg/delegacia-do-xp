"""Modo Flashcards PC-SP (Prazos, Súmulas, Lei Seca e Pegadinhas Vunesp)."""

from __future__ import annotations

import random
from typing import Any

FLASHCARDS_PCSP: tuple[dict[str, str], ...] = (
    # Processo Penal
    {
        "id": "fc_dpp_01",
        "materia": "Direito Processual Penal",
        "frente": "Qual o prazo geral para conclusão do Inquérito Policial com indiciado PRESO e SOLTO no CPP?",
        "verso": "Preso: 10 dias (improrrogável no CPP regra geral, salvo prorrogação excepcional de +15 dias pelo juiz de garantias). Solto: 30 dias (prorrogável).",
        "macete": "Na Lei de Drogas (11.343/06), o prazo é 30 dias (preso) e 90 dias (solto), ambos duplicáveis!",
    },
    {
        "id": "fc_dpp_02",
        "materia": "Direito Processual Penal",
        "frente": "O Delegado de Polícia pode arquivar autos de Inquérito Policial?",
        "verso": "NÃO (art. 17 do CPP — Princípio da Indisponibilidade). Apenas o Ministério Público requer/determina o arquivamento nos termos legais.",
        "macete": "Pegadinha clássica Vunesp: nem por atipicidade evidente o Delegado arquiva o IP.",
    },
    {
        "id": "fc_dpp_03",
        "materia": "Direito Processual Penal",
        "frente": "Quais são os prazos da Prisão Temporária (Lei nº 7.960/89)?",
        "verso": "Regra geral: 5 dias, prorrogável por mais 5. Crimes hediondos ou equiparados: 30 dias, prorrogável por mais 30.",
        "macete": "Temporária só cabe durante o Inquérito Policial e NUNCA de ofício pelo juiz!",
    },
    {
        "id": "fc_dpp_04",
        "materia": "Direito Processual Penal",
        "frente": "Em quanto tempo deve ser encaminhado ao juiz o Auto de Prisão em Flagrante (APF)?",
        "verso": "Em até 24 horas após a realização da prisão (art. 306, § 1º, do CPP), com entrega da nota de culpa ao preso no mesmo prazo.",
        "macete": "24h para: juiz, MP, Defensoria (se sem advogado) e nota de culpa.",
    },
    {
        "id": "fc_dpp_05",
        "materia": "Direito Processual Penal",
        "frente": "O que dispõe a Súmula Vinculante 14 do STF sobre o acesso do advogado ao IP?",
        "verso": "O defensor tem direito de acesso amplo aos elementos de prova já documentados nos autos que digam respeito ao exercício do direito de defesa.",
        "macete": "Já documentado = acesso liberado. Diligências em andamento ainda não documentadas = sigilo mantido.",
    },
    # Direito Penal
    {
        "id": "fc_dp_01",
        "materia": "Direito Penal",
        "frente": "Quais teorias o Código Penal adota para TEMPO e LUGAR do crime?",
        "verso": "Tempo do crime (art. 4º): Teoria da Atividade. Lugar do crime (art. 6º): Teoria da Ubiquidade (ou Mista).",
        "macete": "Mnemônico LUTA: LUgar = Ubiquidade | Tempo = Atividade.",
    },
    {
        "id": "fc_dp_02",
        "materia": "Direito Penal",
        "frente": "Qual a diferença entre Peculato-apropriação, Peculato-desvio e Peculato-furto?",
        "verso": "Apropriação/Desvio (art. 312, caput): agente TEM a posse do bem em razão do cargo. Peculato-furto (art. 312, § 1º): agente NÃO tem a posse, mas subtrai valendo-se da facilidade do cargo.",
        "macete": "Se não tem posse = Peculato-furto (impróprio).",
    },
    {
        "id": "fc_dp_03",
        "materia": "Direito Penal",
        "frente": "Qual a diferença entre Concussão (art. 316) e Corrupção Passiva (art. 317)?",
        "verso": "Concussão: verbo EXIGIR vantagem indevida. Corrupção Passiva: verbos SOLICITAR, RECEBER ou ACEITAR PROMESSA de vantagem indevida.",
        "macete": "CONcussão = CONstranger/Exigir. CORrupção = Pedir/Solicitar.",
    },
    {
        "id": "fc_dp_04",
        "materia": "Direito Penal",
        "frente": "No Arrependimento Posterior (art. 16 do CP), qual o limite temporal e a redução da pena?",
        "verso": "Reparação do dano ou restituição da coisa até o RECEBIMENTO da denúncia ou queixa (crime sem violência/grave ameaça). Pena reduzida de 1/3 a 2/3.",
        "macete": "A Vunesp troca 'recebimento' por 'oferecimento' e '1/3 a 2/3' por '1/6 a 1/3'!",
    },
    {
        "id": "fc_dp_05",
        "materia": "Direito Penal",
        "frente": "Quando se consuma o crime de Roubo e de Furto segundo o STJ/STF (Súmula 582 STJ)?",
        "verso": "Consuma-se com a inversão da posse do bem, ainda que por breve tempo e em seguida haja perseguição, sendo prescindível a posse mansa e pacífica.",
        "macete": "Teoria da Amotio (Apprehensio).",
    },
    # Legislação Especial & Estatuto PC-SP
    {
        "id": "fc_le_01",
        "materia": "Legislação Especial",
        "frente": "Na Lei de Abuso de Autoridade (Lei 13.869/19), exige-se dolo específico?",
        "verso": "SIM (art. 1º, § 1º): finalidade específica de prejudicar outrem, beneficiar a si mesmo/terceiro, ou agir por mero capricho ou satisfação pessoal.",
        "macete": "Divergência na interpretação de lei ou na avaliação de fatos/provas NÃO configura abuso!",
    },
    {
        "id": "fc_le_02",
        "materia": "Legislação Especial",
        "frente": "Na Lei Maria da Penha (Lei 11.340/06), cabe suspensão condicional do processo ou transação penal?",
        "verso": "NÃO (art. 41 da Lei 11.340/06 e Súmula 536 do STJ): não se aplica a Lei 9.099/95 aos crimes praticados com violência doméstica e familiar contra a mulher.",
        "macete": "Também NÃO cabe substituição por pena de cesta básica ou multa isolada (art. 17).",
    },
    {
        "id": "fc_le_03",
        "materia": "Legislação Especial",
        "frente": "No Estatuto do Desarmamento (Lei 10.826/03), qual a diferença entre Posse Irregular (art. 12) e Porte Ilegal (art. 14)?",
        "verso": "Posse Irregular (art. 12): manter arma de uso permitido DENTRO da residência ou local de trabalho (se titular/responsável legal). Porte Ilegal (art. 14): fora desses locais.",
        "macete": "Posse = dentro de casa/trabalho (detenção 1 a 3 anos). Porte = na rua (reclusão 2 a 4 anos).",
    },
    {
        "id": "fc_le_04",
        "materia": "Estatuto PC-SP / Lei 10.261",
        "frente": "Qual o prazo de prescrição das faltas disciplinares na Lei nº 10.261/68 (SP)?",
        "verso": "2 anos: falta sujeita à repreensão, suspensão ou multa. 5 anos: falta sujeita à demissão, demissão a bem do serviço público ou cassação de aposentadoria.",
        "macete": "Se a falta também for crime, aplica-se o prazo prescricional da lei penal (se maior que 5 anos).",
    },
    # Constitucional & Administrativo
    {
        "id": "fc_dc_01",
        "materia": "Direito Constitucional",
        "frente": "Quais crimes são imprescritíveis e inafiançáveis na CF/88 (art. 5º, XLII e XLIV)?",
        "verso": "Racismo (XLII) e Ação de grupos armados, civis ou militares, contra a ordem constitucional e o Estado Democrático (XLIV).",
        "macete": "RA-GA = Imprescritíveis e Inafiançáveis. 3TH (Tráfico, Tortura, Terrorismo, Hediondos) = Inafiançáveis e Insuscetíveis de graça/anistia (mas PRESCREVEM!).",
    },
    {
        "id": "fc_dc_02",
        "materia": "Direito Constitucional",
        "frente": "Às Polícias Civis incumbem quais funções segundo o art. 144, § 4º, da CF/88?",
        "verso": "Ressalvada a competência da União, as funções de polícia judiciária e a apuração de infrações penais, exceto as militares (dirigidas por delegados de polícia de carreira).",
        "macete": "Polícia ostensiva e preservação da ordem pública = Polícia Militar.",
    },
    {
        "id": "fc_da_01",
        "materia": "Direito Administrativo",
        "frente": "Quais são os 5 requisitos (elementos) do Ato Administrativo e quais podem ser discricionários?",
        "verso": "Competência, Finalidade, Forma, Motivo e Objeto (CO-FI-FO-MO-OB). Competência, Finalidade e Forma são sempre vinculados; Motivo e Objeto podem ser discricionários.",
        "macete": "Atributos = PATI (Presunção de legitimidade, Autoexecutoriedade, Tipicidade, Imperatividade).",
    },
    {
        "id": "fc_da_02",
        "materia": "Direito Administrativo",
        "frente": "Na Lei de Improbidade Administrativa reformada (Lei 14.230/21), existe improbidade culposa?",
        "verso": "NÃO! Exige-se DOLO específico (vontade livre e consciente de alcançar o resultado ilícito) em todas as modalidades (arts. 9º, 10 e 11).",
        "macete": "Mero exercício da função pública ou divergência interpretativa não gera improbidade.",
    },
    # Criminologia & Direitos Humanos
    {
        "id": "fc_crim_01",
        "materia": "Criminologia",
        "frente": "Quais são os 4 objetos da Criminologia moderna?",
        "verso": "1) Crime; 2) Criminoso; 3) Vítima; 4) Controle Social (formal e informal).",
        "macete": "Método da Criminologia = Empírico (indutivo/observação da realidade), interdisciplinar — NÃO é ciência normativa como o Direito Penal!",
    },
    {
        "id": "fc_crim_02",
        "materia": "Criminologia",
        "frente": "Diferencie Cifra Negra, Cifra Dourada e Cifra Cinza.",
        "verso": "Cifra Negra: crimes não comunicados/não elucidados. Cifra Dourada: crimes do colarinho branco impunes. Cifra Cinza: crimes registrados na polícia que não chegam a condenação.",
        "macete": "Tema queridinho da Vunesp na PC-SP!",
    },
    # Português, Informática e RLM
    {
        "id": "fc_lp_01",
        "materia": "Língua Portuguesa",
        "frente": "Quando a crase é PROIBIDA na norma culta (casos mais cobrados pela Vunesp)?",
        "verso": "Antes de verbo, palavra masculina, pronomes pessoais/indefinidos/demonstrativos (este/esse/ela/ninguém), expressões com palavras repetidas (cara a cara) e 'a' no singular antes de palavra no plural.",
        "macete": "Crase facultativa: antes de nome próprio feminino, pronome possessivo feminino singular e depois da preposição 'até'.",
    },
    {
        "id": "fc_inf_01",
        "materia": "Informática",
        "frente": "Qual a diferença entre os protocolos de e-mail SMTP, POP3 e IMAP?",
        "verso": "SMTP = Envio de e-mails (Sua Mensagem Tá Partindo). POP3 = Recebimento/download (apaga do servidor por padrão). IMAP = Recebimento/sincronização mantendo no servidor.",
        "macete": "Se precisa acessar o mesmo e-mail em celular e PC sincronizados -> IMAP!",
    },
    {
        "id": "fc_inf_02",
        "materia": "Informática",
        "frente": "No Excel, o que faz o cifrão `$` em `=$A$1*B2` ao arrastar a fórmula?",
        "verso": "Trava (referência absoluta) a coluna A e a linha 1 de `$A$1`, enquanto `B2` (relativa) muda conforme a linha/coluna arrastada.",
        "macete": "Tecla F4 no Excel alterna entre relativa e absoluta!",
    },
    {
        "id": "fc_rlm_01",
        "materia": "Raciocínio Lógico (RLM)",
        "frente": "Como fazer a NEGAÇÃO e as 2 EQUIVALÊNCIAS de 'Se P, então Q' (P → Q)?",
        "verso": "Negação (MANÉ): P ∧ ~Q (Mantém a 1ª E Nega a 2ª). Equivalência 1 (Contrapositiva): ~Q → ~P. Equivalência 2 (NEUMA): ~P ∨ Q.",
        "macete": "A Vunesp cobra P → Q em praticamente TODA prova de RLM!",
    },
)


def listar_materias_flashcards() -> list[str]:
    materias = sorted({c["materia"] for c in FLASHCARDS_PCSP})
    return ["Todas", *materias]


def sortear_flashcards(materia: str = "Todas", seed: int | None = None) -> list[dict[str, str]]:
    pool = [
        dict(c)
        for c in FLASHCARDS_PCSP
        if materia == "Todas" or c["materia"] == materia
    ]
    random.Random(seed).shuffle(pool)
    return pool
