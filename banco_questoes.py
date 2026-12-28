"""Banco de questões inéditas de Lei Seca no estilo Vunesp para PC-SP (Investigador e Escrivão)."""

from __future__ import annotations

import random
from typing import Any

# Cada questão segue o padrão Vunesp: 5 alternativas (A-E), foco em literalidade de lei seca,
# troca de palavras-chave ("poderá"/"deverá", prazos, exceções, "exceto", "incorreta").
QUESTOES_LEI_SECA: tuple[dict[str, Any], ...] = (
    # =========================================================================
    # DIREITO PENAL (CP)
    # =========================================================================
    {
        "id": "dp_01",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 4º",
        "tema": "Tempo do Crime",
        "enunciado": (
            "Nos termos literais do art. 4º do Código Penal brasileiro, considera-se praticado o crime no momento:"
        ),
        "alternativas": {
            "A": "da produção do resultado naturalístico, ainda que diverso do momento da conduta.",
            "B": "da ação ou omissão, ainda que outro seja o momento do resultado.",
            "C": "em que a autoridade policial toma conhecimento formal do fato delituoso.",
            "D": "da consumação ou do último ato executório, exclusivamente nos crimes materiais.",
            "E": "da ação ou omissão, salvo nos crimes permanentes, em que prevalece apenas o resultado.",
        },
        "correta": "B",
        "artigo_literal": "Art. 4º do CP: 'Considera-se praticado o crime no momento da ação ou omissão, ainda que outro seja o momento do resultado.' (Teoria da Atividade).",
        "pegadinha": "A Vunesp costuma misturar Tempo do Crime (Teoria da Atividade — art. 4º) com Lugar do Crime (Teoria da Ubiquidade — art. 6º).",
    },
    {
        "id": "dp_02",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 6º",
        "tema": "Lugar do Crime",
        "enunciado": (
            "De acordo com o art. 6º do Código Penal, considera-se praticado o crime no lugar em que:"
        ),
        "alternativas": {
            "A": "ocorreu a ação ou omissão, no todo ou em parte, bem como onde se produziu ou deveria produzir-se o resultado.",
            "B": "produziu-se exclusivamente o resultado final da conduta criminosa.",
            "C": "ocorreu a ação ou omissão, não importando o local em que deveria produzir-se o resultado.",
            "D": "foi instaurado o inquérito policial ou lavrado o auto de prisão em flagrante.",
            "E": "reside o autor da infração penal ou onde foi apreendido o objeto do crime.",
        },
        "correta": "A",
        "artigo_literal": "Art. 6º do CP: 'Considera-se praticado o crime no lugar em que ocorreu a ação ou omissão, no todo ou em parte, bem como onde se produziu ou deveria produzir-se o resultado.' (Teoria da Ubiquidade / Mista).",
        "pegadinha": "Mnemônico clássico para PC-SP: LUTA — LUgar = Ubiquidade; Tempo = Atividade.",
    },
    {
        "id": "dp_03",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 14, II e parágrafo único",
        "tema": "Tentativa",
        "enunciado": (
            "Segundo a redação literal do Código Penal acerca do crime tentado, salvo disposição em contrário, pune-se a tentativa com a pena correspondente ao crime consumado, diminuída de:"
        ),
        "alternativas": {
            "A": "um sexto a um terço.",
            "B": "um terço até a metade.",
            "C": "um a dois terços.",
            "D": "metade a dois terços.",
            "E": "um sexto a dois terços.",
        },
        "correta": "C",
        "artigo_literal": "Art. 14, parágrafo único, do CP: 'Salvo disposição em contrário, pune-se a tentativa com a pena correspondente ao crime consumado, diminuída de um a dois terços.'",
        "pegadinha": "A Vunesp adora trocar frações: tentativa (1/3 a 2/3), arrependimento posterior (1/3 a 2/3), erro de proibição evitável (1/6 a 1/3).",
    },
    {
        "id": "dp_04",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 16",
        "tema": "Arrependimento Posterior",
        "enunciado": (
            "Conforme dispõe o art. 16 do Código Penal, nos crimes cometidos sem violência ou grave ameaça à pessoa, reparado o dano ou restituída a coisa, até o recebimento da denúncia ou da queixa, por ato voluntário do agente, a pena será:"
        ),
        "alternativas": {
            "A": "extinta pela perda do objeto da ação penal.",
            "B": "reduzida de um sexto a um terço.",
            "C": "reduzida de um a dois terços.",
            "D": "substituída obrigatoriamente por pena restritiva de direitos.",
            "E": "reduzida pela metade, desde que haja concordância da vítima.",
        },
        "correta": "C",
        "artigo_literal": "Art. 16 do CP: 'Nos crimes cometidos sem violência ou grave ameaça à pessoa, reparado o dano ou restituída a coisa, até o recebimento da denúncia ou da queixa, por ato voluntário do agente, a pena será reduzida de um a dois terços.'",
        "pegadinha": "Atenção ao marco temporal: 'até o RECEBIMENTO da denúncia ou da queixa' (a Vunesp troca por 'oferecimento').",
    },
    {
        "id": "dp_05",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 23 e Art. 24",
        "tema": "Estado de Necessidade",
        "enunciado": (
            "De acordo com o art. 24 do Código Penal, NÃO pode alegar estado de necessidade:"
        ),
        "alternativas": {
            "A": "quem praticou o fato para salvar direito alheio de perigo atual.",
            "B": "quem tinha o dever legal de enfrentar o perigo.",
            "C": "o agente que desconhecia a existência de outro modo de evitar o perigo.",
            "D": "quem agiu para evitar perigo não provocado por sua vontade.",
            "E": "o particular que prestou socorro em situação de calamidade pública.",
        },
        "correta": "B",
        "artigo_literal": "Art. 24, § 1º, do CP: 'Não pode alegar estado de necessidade quem tinha o dever legal de enfrentar o perigo.'",
        "pegadinha": "Cuidado: na legítima defesa não há essa restrição expressa de 'dever legal', apenas no estado de necessidade.",
    },
    {
        "id": "dp_06",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 121, § 2º",
        "tema": "Homicídio Qualificado",
        "enunciado": (
            "Assinale a alternativa que apresenta uma circunstância qualificadora do crime de homicídio expressamente prevista no § 2º do art. 121 do Código Penal:"
        ),
        "alternativas": {
            "A": "Se o crime é praticado por motivo de relevante valor social ou moral.",
            "B": "Se o crime é praticado sob o domínio de violenta emoção, logo em seguida a injusta provocação da vítima.",
            "C": "Se o crime é praticado à traição, de emboscada, ou mediante dissimulação ou outro recurso que dificulte ou torne impossível a defesa do ofendido.",
            "D": "Se o crime é praticado contra pessoa maior de 60 anos, sem emprego de violência.",
            "E": "Se o agente comete o crime por inobservância de regra técnica de profissão, arte ou ofício.",
        },
        "correta": "C",
        "artigo_literal": "Art. 121, § 2º, IV, do CP: 'à traição, de emboscada, ou mediante dissimulação ou outro recurso que dificulte ou torne impossível a defesa do ofendido.'",
        "pegadinha": "As letras A e B são causas de diminuição de pena (homicídio privilegiado, § 1º); a letra E é causa de aumento no homicídio culposo (§ 4º).",
    },
    {
        "id": "dp_07",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 155, § 1º",
        "tema": "Furto Noturno",
        "enunciado": (
            "Nos exatos termos do § 1º do art. 155 do Código Penal, no crime de furto, a pena aumenta-se de um terço se o crime é praticado:"
        ),
        "alternativas": {
            "A": "em concurso de duas ou mais pessoas.",
            "B": "com destruição ou rompimento de obstáculo à subtração da coisa.",
            "C": "durante o repouso noturno.",
            "D": "com abuso de confiança, ou mediante fraude, escalada ou destreza.",
            "E": "mediante emprego de chave falsa.",
        },
        "correta": "C",
        "artigo_literal": "Art. 155, § 1º, do CP: 'A pena aumenta-se de um terço, se o crime é praticado durante o repouso noturno.'",
        "pegadinha": "As letras A, B, D e E são qualificadoras do furto (§ 4º, pena de reclusão de 2 a 8 anos), e NÃO causas de aumento de 1/3.",
    },
    {
        "id": "dp_08",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 312 e Art. 317",
        "tema": "Crimes contra a Administração Pública",
        "enunciado": (
            "Segundo a literalidade do art. 317 do Código Penal, configura corrupção passiva:"
        ),
        "alternativas": {
            "A": "oferecer ou prometer vantagem indevida a funcionário público, para determiná-lo a praticar, omitir ou retardar ato de ofício.",
            "B": "exigir, para si ou para outrem, direta ou indiretamente, ainda que fora da função ou antes de assumi-la, mas em razão dela, vantagem indevida.",
            "C": "solicitar ou receber, para si ou para outrem, direta ou indiretamente, ainda que fora da função ou antes de assumi-la, mas em razão dela, vantagem indevida, ou aceitar promessa de tal vantagem.",
            "D": "apropriar-se o funcionário público de dinheiro, valor ou qualquer outro bem móvel, público ou particular, de que tem a posse em razão do cargo, ou desviá-lo, em proveito próprio ou alheio.",
            "E": "retardar ou deixar de praticar, indevidamente, ato de ofício, ou praticá-lo contra disposição expressa de lei, para satisfazer interesse ou sentimento pessoal.",
        },
        "correta": "C",
        "artigo_literal": "Art. 317 do CP (Corrupção passiva): 'Solicitar ou receber, para si ou para outrem, direta ou indiretamente, ainda que fora da função ou antes de assumi-la, mas em razão dela, vantagem indevida, ou aceitar promessa de tal vantagem.'",
        "pegadinha": "Diferença campeã na Vunesp: Exigir = Concussão (art. 316); Solicitar/Receber/Aceitar promessa = Corrupção passiva (art. 317); Oferecer/Prometer = Corrupção ativa (art. 333).",
    },
    # =========================================================================
    # DIREITO PROCESSUAL PENAL (CPP)
    # =========================================================================
    {
        "id": "dpp_01",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 10",
        "tema": "Prazo do Inquérito Policial",
        "enunciado": (
            "Nos termos do caput do art. 10 do Código de Processo Penal, o inquérito deverá terminar no prazo de:"
        ),
        "alternativas": {
            "A": "10 dias, se o indiciado tiver sido preso em flagrante, ou estiver preso preventivamente, contado o prazo, nesta hipótese, a partir do dia em que se executar a ordem de prisão, ou no prazo de 30 dias, quando estiver solto, mediante fiança ou sem ela.",
            "B": "15 dias, se o indiciado estiver preso, prorrogável por igual período, ou no prazo de 30 dias, se estiver solto.",
            "C": "30 dias, se o indiciado estiver preso em flagrante ou preventivamente, ou no prazo de 90 dias, se estiver solto.",
            "D": "10 dias, se o indiciado estiver preso, improrrogáveis, ou no prazo de 60 dias, quando estiver solto.",
            "E": "5 dias, se o indiciado estiver preso em flagrante, ou no prazo de 15 dias, se estiver solto.",
        },
        "correta": "A",
        "artigo_literal": "Art. 10 do CPP: 'O inquérito deverá terminar no prazo de 10 dias, se o indiciado tiver sido preso em flagrante, ou estiver preso preventivamente, contado o prazo, nesta hipótese, a partir do dia em que se executar a ordem de prisão, ou no prazo de 30 dias, quando estiver solto, mediante fiança ou sem ela.'",
        "pegadinha": "Não confunda o CPP (10d preso / 30d solto) com a Lei de Drogas (30d preso / 90d solto, duplicáveis).",
    },
    {
        "id": "dpp_02",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 17 e Art. 18",
        "tema": "Arquivamento do Inquérito Policial",
        "enunciado": (
            "Sobre o arquivamento do inquérito policial no Código de Processo Penal, assinale a alternativa CORRETA segundo o texto expresso da lei:"
        ),
        "alternativas": {
            "A": "A autoridade policial poderá mandar arquivar autos de inquérito quando não houver indícios suficientes de autoria.",
            "B": "Depois de ordenado o arquivamento pela autoridade judiciária, por falta de base para a denúncia, a autoridade policial não poderá proceder a novas pesquisas, ainda que tenha notícia de outras provas.",
            "C": "A autoridade policial não poderá mandar arquivar autos de inquérito.",
            "D": "O delegado de polícia poderá arquivar o inquérito policial apenas nos crimes de ação penal privada.",
            "E": "Arquivado o inquérito policial, fica definitivamente extinta a punibilidade do investigado.",
        },
        "correta": "C",
        "artigo_literal": "Art. 17 do CPP: 'A autoridade policial não poderá mandar arquivar autos de inquérito.' / Art. 18 do CPP: 'Depois de ordenado o arquivamento do inquérito pela autoridade judiciária, por falta de base para a denúncia, a autoridade policial poderá proceder a novas pesquisas, se de outras provas tiver notícia.'",
        "pegadinha": "Indisponibilidade do IP: o Delegado NUNCA pode mandar arquivar autos de inquérito policial.",
    },
    {
        "id": "dpp_03",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 5º, § 4º e § 5º",
        "tema": "Início do Inquérito Policial",
        "enunciado": (
            "Conforme dispõe expressamente o art. 5º do Código de Processo Penal, nos crimes de ação pública condicionada à representação e nos crimes de ação privada, o inquérito policial:"
        ),
        "alternativas": {
            "A": "será iniciado de ofício pela autoridade policial, que comunicará o ofendido em seguida.",
            "B": "não poderá ser iniciado sem a representação (no primeiro caso) ou sem requerimento de quem tenha qualidade para intentá-la (no segundo caso).",
            "C": "dependerá sempre de prévia autorização judicial fundamentada.",
            "D": "poderá ser iniciado por requisição de qualquer cidadão do povo, independentemente da vontade da vítima.",
            "E": "só poderá ser instaurado após audiência de conciliação perante o Ministério Público.",
        },
        "correta": "B",
        "artigo_literal": "Art. 5º, § 4º e § 5º, do CPP: '§ 4º O inquérito, nos crimes em que a ação pública depender de representação, não poderá sem ela ser iniciado. § 5º Nos crimes de ação privada, a autoridade policial somente poderá proceder a inquérito a requerimento de quem tenha qualidade para intentá-la.'",
        "pegadinha": "Nos crimes de ação penal pública INCONDICIONADA é que o IP pode ser iniciado de ofício.",
    },
    {
        "id": "dpp_04",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 302",
        "tema": "Modalidades de Flagrante",
        "enunciado": (
            "De acordo com o art. 302 do Código de Processo Penal, considera-se em flagrante delito quem:"
        ),
        "alternativas": {
            "A": "apresenta-se espontaneamente à autoridade policial horas após o crime, confessando a autoria.",
            "B": "é encontrado, logo depois, com instrumentos, armas, objetos ou papéis que façam presumir ser ele autor da infração.",
            "C": "teve a prisão decretada por mandado judicial após o encerramento da instrução criminal.",
            "D": "é reconhecido por testemunhas no dia seguinte ao fato, sem estar na posse de qualquer objeto relacionado ao crime.",
            "E": "possui condenação criminal transitada em julgado por delito da mesma espécie.",
        },
        "correta": "B",
        "artigo_literal": "Art. 302, IV, do CPP (Flagrante presumido/ficto): 'é encontrado, logo depois, com instrumentos, armas, objetos ou papéis que façam presumir ser ele autor da infração.'",
        "pegadinha": "Apresentação espontânea NÃO configura flagrante delito.",
    },
    {
        "id": "dpp_05",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 306, § 1º",
        "tema": "Comunicação da Prisão em Flagrante",
        "enunciado": (
            "Nos termos do art. 306, § 1º, do Código de Processo Penal, após a prisão em flagrante, o auto de prisão em flagrante será encaminhado ao juiz competente e, caso o autuado não informe o nome de seu advogado, cópia integral para a Defensoria Pública, no prazo máximo de:"
        ),
        "alternativas": {
            "A": "12 horas.",
            "B": "24 horas.",
            "C": "48 horas.",
            "D": "72 horas.",
            "E": "5 dias.",
        },
        "correta": "B",
        "artigo_literal": "Art. 306, § 1º, do CPP: 'Em até 24 (vinte e quatro) horas após a realização da prisão, será encaminhado ao juiz competente o auto de prisão em flagrante e, caso o autuado não informe o nome de seu advogado, cópia integral para a Defensoria Pública.'",
        "pegadinha": "No mesmo prazo de 24 horas será entregue ao preso a nota de culpa (art. 306, § 2º).",
    },
    {
        "id": "dpp_06",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 158-A e 158-B",
        "tema": "Cadeia de Custódia",
        "enunciado": (
            "Segundo o art. 158-A do Código de Processo Penal, considera-se cadeia de custódia o conjunto de todos os procedimentos utilizados para:"
        ),
        "alternativas": {
            "A": "garantir o sigilo absoluto dos autos do inquérito policial perante o advogado do indiciado.",
            "B": "manter e documentar a história cronológica do vestígio coletado em locais ou em vítimas de crimes, para rastrear sua posse e manuseio a partir de seu reconhecimento até o descarte.",
            "C": "substituir o exame de corpo de delito nos crimes que deixam vestígios.",
            "D": "assegurar a custódia cautelar do preso provisório em estabelecimento prisional adequado.",
            "E": "permitir o interrogatório do réu por videoconferência sem necessidade de fundamentação.",
        },
        "correta": "B",
        "artigo_literal": "Art. 158-A do CPP: 'Considera-se cadeia de custódia o conjunto de todos os procedimentos utilizados para manter e documentar a história cronológica do vestígio coletado em locais ou em vítimas de crimes, para rastrear sua posse e manuseio a partir de seu reconhecimento até o descarte.'",
        "pegadinha": "Atenção aos extremos da cadeia de custódia: vai do RECONHECIMENTO até o DESCARTE.",
    },
    {
        "id": "dpp_07",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 245",
        "tema": "Busca Domiciliar",
        "enunciado": (
            "De acordo com o art. 245 do Código de Processo Penal, as buscas domiciliares serão executadas:"
        ),
        "alternativas": {
            "A": "a qualquer hora do dia ou da noite, independentemente do consentimento do morador.",
            "B": "de dia, e, antes de penetrarem na casa, os executores mostrarão e lerão o mandado ao morador, ou a quem o represente, intimando-o, em seguida, a abrir a porta.",
            "C": "exclusivamente entre 8h e 18h, sendo vedado o arrombamento em caso de desobediência.",
            "D": "somente na presença do advogado do morador e de representante do Ministério Público.",
            "E": "de dia ou de noite, bastando a assinatura de duas testemunhas após a diligência.",
        },
        "correta": "B",
        "artigo_literal": "Art. 245 do CPP: 'As buscas domiciliares serão executadas de dia, e, antes de penetrarem na casa, os executores mostrarão e lerão o mandado ao morador, ou a quem o represente, intimando-o, em seguida, a abrir a porta.'",
        "pegadinha": "Mandado judicial de busca domiciliar só pode ser cumprido DE DIA (art. 5º, XI, da CF e art. 245 do CPP).",
    },
    # =========================================================================
    # LEGISLAÇÃO ESPECIAL
    # =========================================================================
    {
        "id": "le_01",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 11.343/2006 (Lei de Drogas) — Art. 51",
        "tema": "Prazo do Inquérito na Lei de Drogas",
        "enunciado": (
            "Nos termos do art. 51 da Lei nº 11.343/2006 (Lei de Drogas), o inquérito policial será concluído no prazo de:"
        ),
        "alternativas": {
            "A": "10 dias, se o indiciado estiver preso, e de 30 dias, quando solto, improrrogáveis.",
            "B": "30 dias, se o indiciado estiver preso, e de 90 dias, quando solto, podendo ambos os prazos ser duplicados pelo juiz, ouvido o Ministério Público, mediante pedido justificado da autoridade de polícia judiciária.",
            "C": "15 dias, se o indiciado estiver preso, e de 60 dias, quando solto, prorrogáveis uma única vez por 15 dias.",
            "D": "30 dias, se o indiciado estiver preso, e de 60 dias, quando solto, sem possibilidade de duplicação.",
            "E": "20 dias, se o indiciado estiver preso, e de 45 dias, quando solto.",
        },
        "correta": "B",
        "artigo_literal": "Art. 51 e parágrafo único da Lei nº 11.343/2006: 30 dias (preso) / 90 dias (solto), podendo ser duplicados pelo juiz, ouvido o MP, mediante pedido justificado da autoridade policial.",
        "pegadinha": "Questão clássica da PC-SP! Lembre-se: Drogas = 30/90 (duplicáveis = até 60/180).",
    },
    {
        "id": "le_02",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 8.072/1990 (Crimes Hediondos) — Art. 2º, § 4º",
        "tema": "Prisão Temporária em Crimes Hediondos",
        "enunciado": (
            "De acordo com o art. 2º, § 4º, da Lei nº 8.072/1990 (Lei dos Crimes Hediondos), a prisão temporária, nos crimes hediondos e equiparados, terá o prazo de:"
        ),
        "alternativas": {
            "A": "5 dias, prorrogável por igual período em caso de extrema e comprovada necessidade.",
            "B": "10 dias, prorrogável por mais 10 dias.",
            "C": "15 dias, improrrogáveis.",
            "D": "30 dias, prorrogável por igual período em caso de extrema e comprovada necessidade.",
            "E": "60 dias, vedada a prorrogação.",
        },
        "correta": "D",
        "artigo_literal": "Art. 2º, § 4º, da Lei nº 8.072/1990: 'A prisão temporária, sobre a qual dispõe a Lei nº 7.960, de 21 de dezembro de 1989, nos crimes previstos neste artigo, terá o prazo de 30 (trinta) dias, prorrogável por igual período em caso de extrema e comprovada necessidade.'",
        "pegadinha": "Regra geral da Lei 7.960/89: 5 dias + 5 dias. Hediondos/equiparados: 30 dias + 30 dias!",
    },
    {
        "id": "le_03",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 11.340/2006 (Maria da Penha) — Art. 12-C",
        "tema": "Afastamento do Agressor pela Autoridade Policial",
        "enunciado": (
            "Conforme o art. 12-C da Lei Maria da Penha (Lei nº 11.340/2006), verificada a existência de risco atual ou iminente à vida ou à integridade física ou psicológica da mulher ou de seus dependentes, o agressor será imediatamente afastado do lar pelo delegado de polícia, quando o Município não for sede de comarca, devendo o juiz ser comunicado no prazo máximo de:"
        ),
        "alternativas": {
            "A": "12 horas.",
            "B": "24 horas.",
            "C": "48 horas.",
            "D": "72 horas.",
            "E": "5 dias.",
        },
        "correta": "B",
        "artigo_literal": "Art. 12-C, § 1º, da Lei nº 11.340/2006: 'Nas hipóteses dos incisos II e III do caput deste artigo, o juiz será comunicado no prazo máximo de 24 (vinte e quatro) horas e decidirá, em igual prazo, sobre a manutenção ou a revogação da medida aplicada...'",
        "pegadinha": "24h para comunicar o juiz, e 24h para o juiz decidir (não confunda com 48h de remessa do expediente das medidas requeridas pela ofendida no art. 12, III).",
    },
    {
        "id": "le_04",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 13.869/2019 (Abuso de Autoridade) — Art. 1º, § 1º e § 2º",
        "tema": "Elemento Subjetivo no Abuso de Autoridade",
        "enunciado": (
            "Nos termos do art. 1º da Lei nº 13.869/2019 (Lei de Abuso de Autoridade), as condutas descritas constituem crime de abuso de autoridade quando praticadas pelo agente com a finalidade específica de:"
        ),
        "alternativas": {
            "A": "prejudicar outrem ou beneficiar a si mesmo ou a terceiro, ou, ainda, por mero capricho ou satisfação pessoal.",
            "B": "cumprir estritamente o dever legal, ainda que haja divergência na interpretação de lei.",
            "C": "prejudicar outrem ou beneficiar a si mesmo, admitindo-se a modalidade culposa quando houver erro grosseiro.",
            "D": "exercer o poder hierárquico, independentemente de qualquer intenção específica do agente.",
            "E": "obter exclusivamente vantagem econômica ilícita para si ou para terceiro.",
        },
        "correta": "A",
        "artigo_literal": "Art. 1º, § 1º, da Lei nº 13.869/2019: 'As condutas descritas nesta Lei constituem crime de abuso de autoridade quando praticadas pelo agente com a finalidade específica de prejudicar outrem ou beneficiar a si mesmo ou a terceiro, ou, ainda, por mero capricho ou satisfação pessoal.'",
        "pegadinha": "Não existe abuso de autoridade culposo! E a divergência na interpretação de lei ou avaliação de fatos/provas NÃO configura abuso (§ 2º).",
    },
    {
        "id": "le_05",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 12.850/2013 (Organizações Criminosas) — Art. 1º, § 1º",
        "tema": "Conceito Legal de Organização Criminosa",
        "enunciado": (
            "Segundo o art. 1º, § 1º, da Lei nº 12.850/2013, considera-se organização criminosa a associação de:"
        ),
        "alternativas": {
            "A": "3 ou mais pessoas estruturalmente ordenada e caracterizada pela divisão de tarefas, com objetivo de obter vantagem de qualquer natureza, mediante a prática de infrações penais com penas máximas superiores a 2 anos.",
            "B": "4 ou mais pessoas estruturalmente ordenada e caracterizada pela divisão de tarefas, ainda que informalmente, com objetivo de obter, direta ou indiretamente, vantagem de qualquer natureza, mediante a prática de infrações penais cujas penas máximas sejam superiores a 4 anos, ou que sejam de caráter transnacional.",
            "C": "2 ou mais pessoas reunidas de forma estável para a prática de crimes hediondos ou equiparados.",
            "D": "4 ou mais pessoas, obrigatoriamente armadas, com objetivo exclusivo de obter vantagem patrimonial, mediante crimes com pena mínima superior a 4 anos.",
            "E": "5 ou mais pessoas associadas para a prática de qualquer contravenção penal ou crime culposo.",
        },
        "correta": "B",
        "artigo_literal": "Art. 1º, § 1º, da Lei nº 12.850/2013: 4 ou mais pessoas + divisão de tarefas (ainda que informalmente) + vantagem de qualquer natureza + infrações com penas MÁXIMAS superiores a 4 anos, ou de caráter transnacional.",
        "pegadinha": "A Vunesp troca: '4 ou mais' por '3 ou mais' (Associação Criminosa art. 288 CP é 3+), 'penas máximas' por 'mínimas', e 'superiores a 4 anos' por 'iguais ou superiores'.",
    },
    {
        "id": "le_06",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 10.826/2003 (Estatuto do Desarmamento) — Art. 14",
        "tema": "Porte Ilegal de Arma de Fogo de Uso Permitido",
        "enunciado": (
            "De acordo com o art. 14 da Lei nº 10.826/2003, portar, deter, adquirir, fornecer, receber, ter em depósito, transportar, ceder, ainda que gratuitamente, emprestar, remeter, empregar, manter sob guarda ou ocultar arma de fogo, acessório ou munição, de uso permitido, sem autorização e em desacordo com determinação legal ou regulamentar, sujeita o agente à pena de:"
        ),
        "alternativas": {
            "A": "detenção, de 1 a 3 anos, e multa.",
            "B": "reclusão, de 2 a 4 anos, e multa.",
            "C": "reclusão, de 3 a 6 anos, e multa.",
            "D": "reclusão, de 4 a 8 anos, e multa.",
            "E": "detenção, de 6 meses a 2 anos, ou multa.",
        },
        "correta": "B",
        "artigo_literal": "Art. 14 do Estatuto do Desarmamento: 'Pena – reclusão, de 2 (dois) a 4 (quatro) anos, e multa.' (Posse irregular no art. 12 é detenção de 1 a 3 anos).",
        "pegadinha": "Posse irregular (art. 12, dentro de casa/trabalho) = detenção 1 a 3 anos. Porte ilegal (art. 14) = reclusão 2 a 4 anos.",
    },
    # =========================================================================
    # DIREITO CONSTITUCIONAL (CF/88)
    # =========================================================================
    {
        "id": "dc_01",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 5º, XI",
        "tema": "Inviolabilidade de Domicílio",
        "enunciado": (
            "Nos termos literais do art. 5º, inciso XI, da Constituição Federal, a casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, SALVO:"
        ),
        "alternativas": {
            "A": "em caso de flagrante delito ou desastre, ou para prestar socorro, a qualquer hora, ou, durante o dia, por determinação judicial.",
            "B": "em caso de flagrante delito ou por determinação de autoridade policial, a qualquer hora do dia ou da noite.",
            "C": "mediante determinação judicial, durante o dia ou durante a noite, nos crimes hediondos.",
            "D": "para cumprimento de mandado de intimação ou condução coercitiva, durante o repouso noturno.",
            "E": "exclusivamente em caso de desastre ou estado de sítio decretado pelo Congresso Nacional.",
        },
        "correta": "A",
        "artigo_literal": "Art. 5º, XI, da CF/88: 'a casa é asilo inviolável do indivíduo, ninguém nela podendo penetrar sem consentimento do morador, salvo em caso de flagrante delito ou desastre, ou para prestar socorro, ou, durante o dia, por determinação judicial;'",
        "pegadinha": "A determinação judicial só autoriza a entrada DURANTE O DIA; flagrante, desastre e socorro autorizam a qualquer hora.",
    },
    {
        "id": "dc_02",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 5º, XLIII e XLIV",
        "tema": "Crimes Inafiançáveis e Imprescritíveis",
        "enunciado": (
            "Conforme o texto expresso da Constituição Federal (art. 5º, XLII, XLIII e XLIV), são crimes imprescritíveis e inafiançáveis:"
        ),
        "alternativas": {
            "A": "a prática do racismo e o tráfico ilícito de entorpecentes.",
            "B": "a prática da tortura e a ação de grupos armados contra a ordem constitucional.",
            "C": "a prática do racismo e a ação de grupos armados, civis ou militares, contra a ordem constitucional e o Estado Democrático.",
            "D": "os crimes hediondos, o terrorismo e a tortura.",
            "E": "todos os crimes dolosos contra a vida submetidos ao Tribunal do Júri.",
        },
        "correta": "C",
        "artigo_literal": "Art. 5º, XLII (racismo: inafiançável e imprescritível) e XLIV (ação de grupos armados: inafiançável e imprescritível).",
        "pegadinha": "Mnemônico 3TH + RAÇÃO: Tortura, Tráfico, Terrorismo e Hediondos = Inafiançáveis e Insuscetíveis de graça/anistia (mas PRESCREVEM). RA-ÇÃO (Racismo e Ação de grupos armados) = Inafiançáveis e IMPRESCRITÍVEIS.",
    },
    {
        "id": "dc_03",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 5º, LXVIII a LXXIII",
        "tema": "Remédios Constitucionais",
        "enunciado": (
            "Segundo o art. 5º, inciso LXIX, da Constituição Federal, conceder-se-á mandado de segurança para proteger direito líquido e certo, não amparado por:"
        ),
        "alternativas": {
            "A": "ação popular ou ação civil pública.",
            "B": "habeas corpus ou habeas data.",
            "C": "mandado de injunção ou reclamação constitucional.",
            "D": "habeas corpus ou ação popular.",
            "E": "habeas data ou mandado de injunção.",
        },
        "correta": "B",
        "artigo_literal": "Art. 5º, LXIX, da CF/88: 'conceder-se-á mandado de segurança para proteger direito líquido e certo, não amparado por habeas corpus ou habeas data, quando o responsável pela ilegalidade ou abuso de poder for autoridade pública ou agente de pessoa jurídica no exercício de atribuições do Poder Público;'",
        "pegadinha": "O Mandado de Segurança tem caráter residual exclusivamente em relação ao Habeas Corpus e ao Habeas Data.",
    },
    {
        "id": "dc_04",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 144, § 4º",
        "tema": "Polícia Civil na Segurança Pública",
        "enunciado": (
            "Nos termos literais do art. 144, § 4º, da Constituição Federal, às polícias civis, dirigidas por delegados de polícia de carreira, incumbem, ressalvada a competência da União:"
        ),
        "alternativas": {
            "A": "a polícia ostensiva e a preservação da ordem pública.",
            "B": "as funções de polícia judiciária e a apuração de infrações penais, exceto as militares.",
            "C": "a apuração de infrações penais contra a ordem política e social, inclusive as militares.",
            "D": "a segurança viária e o patrulhamento ostensivo das rodovias estaduais e federais.",
            "E": "exclusivamente a execução de mandados de prisão expedidos pela Justiça Estadual.",
        },
        "correta": "B",
        "artigo_literal": "Art. 144, § 4º, da CF/88: 'Às polícias civis, dirigidas por delegados de polícia de carreira, incumbem, ressalvada a competência da União, as funções de polícia judiciária e a apuração de infrações penais, exceto as militares.'",
        "pegadinha": "Atenção à ressalva dupla do dispositivo: 'ressalvada a competência da União' e 'exceto as militares'.",
    },
    {
        "id": "dc_05",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 37, caput e II",
        "tema": "Administração Pública na CF/88",
        "enunciado": (
            "De acordo com o art. 37, inciso III, da Constituição Federal, o prazo de validade do concurso público será de:"
        ),
        "alternativas": {
            "A": "até dois anos, prorrogável uma vez, por igual período.",
            "B": "dois anos, improrrogável.",
            "C": "até um ano, prorrogável por até dois anos.",
            "D": "até quatro anos, prorrogável por igual período.",
            "E": "até dois anos, prorrogável quantas vezes forem necessárias no interesse da Administração.",
        },
        "correta": "A",
        "artigo_literal": "Art. 37, III, da CF/88: 'o prazo de validade do concurso público será de até dois anos, prorrogável uma vez, por igual período;'",
        "pegadinha": "Atenção à palavra 'ATÉ': não é obrigatoriamente 2 anos, é de ATÉ 2 anos, prorrogável UMA vez por igual período.",
    },
    # =========================================================================
    # DIREITO ADMINISTRATIVO
    # =========================================================================
    {
        "id": "da_01",
        "materia": "Direito Administrativo",
        "diploma": "Lei nº 8.429/1992 (Improbidade Administrativa) — Art. 1º, § 1º e § 2º",
        "tema": "Elemento Subjetivo na Improbidade",
        "enunciado": (
            "Conforme a redação atual da Lei nº 8.429/1992 (Lei de Improbidade Administrativa), consideram-se atos de improbidade administrativa as condutas:"
        ),
        "alternativas": {
            "A": "dolosas ou culposas que causem prejuízo ao erário.",
            "B": "exclusivamente dolosas tipificadas nos arts. 9º, 10 e 11 da Lei, exigindo-se a comprovação de vontade livre e consciente de alcançar o resultado ilícito.",
            "C": "dolosas para enriquecimento ilícito e culposas para violação aos princípios da administração pública.",
            "D": "praticadas por erro grosseiro ou divergência interpretativa razoável da lei.",
            "E": "praticadas por qualquer agente público, presumindo-se o dolo pelo mero exercício da função.",
        },
        "correta": "B",
        "artigo_literal": "Art. 1º, § 1º e § 2º, da Lei nº 8.429/1992 (redação da Lei nº 14.230/2021): 'Consideram-se atos de improbidade administrativa as condutas dolosas tipificadas nos arts. 9º, 10 e 11 desta Lei...' — não há mais improbidade culposa!",
        "pegadinha": "A Vunesp cobra muito a reforma da Lei 14.230/2021: acabou a modalidade culposa até mesmo no art. 10 (prejuízo ao erário).",
    },
    {
        "id": "da_02",
        "materia": "Direito Administrativo",
        "diploma": "Lei nº 8.429/1992 (Improbidade Administrativa) — Art. 23",
        "tema": "Prescrição na Improbidade Administrativa",
        "enunciado": (
            "Nos termos do art. 23 da Lei nº 8.429/1992 (com redação dada pela Lei nº 14.230/2021), a ação para a aplicação das sanções previstas nessa Lei prescreve em:"
        ),
        "alternativas": {
            "A": "5 anos, contados do término do exercício de mandato, de cargo em comissão ou de função de confiança.",
            "B": "8 anos, contados a partir da ocorrência do fato ou, no caso de infrações permanentes, do dia em que cessou a permanência.",
            "C": "10 anos, contados da instauração do inquérito civil.",
            "D": "3 anos, contados da ciência do fato pela autoridade competente.",
            "E": "4 anos, contados da data de publicação do ato administrativo.",
        },
        "correta": "B",
        "artigo_literal": "Art. 23 da Lei nº 8.429/1992: 'A ação para a aplicação das sanções previstas nesta Lei prescreve em 8 (oito) anos, contados a partir da ocorrência do fato ou, no caso de infrações permanentes, do dia em que cessou a permanência.'",
        "pegadinha": "Antes da reforma de 2021 eram 5 anos após o término do mandato/cargo. Hoje são 8 anos contados do FATO.",
    },
    {
        "id": "da_03",
        "materia": "Direito Administrativo",
        "diploma": "Lei nº 9.784/1999 (Processo Administrativo) — Art. 54",
        "tema": "Decadência para Anular Atos Administrativos",
        "enunciado": (
            "Segundo o art. 54 da Lei nº 9.784/1999, o direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os destinatários decai em:"
        ),
        "alternativas": {
            "A": "2 anos, contados da data da ciência do vício pela chefia imediata.",
            "B": "5 anos, contados da data em que foram praticados, salvo comprovada má-fé.",
            "C": "10 anos, contados da publicação no Diário Oficial, independentemente de boa-fé.",
            "D": "3 anos, contados da data em que foram praticados, ainda que haja má-fé.",
            "E": "5 anos, contados exclusivamente do trânsito em julgado administrativo.",
        },
        "correta": "B",
        "artigo_literal": "Art. 54 da Lei nº 9.784/1999: 'O direito da Administração de anular os atos administrativos de que decorram efeitos favoráveis para os destinatários decai em cinco anos, contados da data em que foram praticados, salvo comprovada má-fé.'",
        "pegadinha": "Atenção à exceção: 'salvo comprovada má-fé' (havendo má-fé, não ocorre a decadência quinquenal).",
    },
    {
        "id": "da_04",
        "materia": "Direito Administrativo",
        "diploma": "Constituição Federal — Art. 37, § 6º",
        "tema": "Responsabilidade Civil do Estado",
        "enunciado": (
            "Nos termos do art. 37, § 6º, da Constituição Federal, as pessoas jurídicas de direito público e as de direito privado prestadoras de serviços públicos responderão pelos danos que seus agentes, nessa qualidade, causarem a terceiros, assegurado o direito de regresso contra o responsável nos casos de:"
        ),
        "alternativas": {
            "A": "dolo ou culpa.",
            "B": "dolo exclusivo, vedada a responsabilização por culpa.",
            "C": "culpa grave ou gravíssima, apenas.",
            "D": "responsabilidade objetiva do agente público perante o Estado.",
            "E": "improbidade administrativa previamente condenada no âmbito criminal.",
        },
        "correta": "A",
        "artigo_literal": "Art. 37, § 6º, da CF/88: 'As pessoas jurídicas de direito público e as de direito privado prestadoras de serviços públicos responderão pelos danos que seus agentes, nessa qualidade, causarem a terceiros, assegurado o direito de regresso contra o responsável nos casos de dolo ou culpa.'",
        "pegadinha": "Estado responde OBJETIVAMENTE perante a vítima; mas o agente responde SUBJETIVAMENTE (dolo ou culpa) na ação de regresso.",
    },
    # =========================================================================
    # DIREITOS HUMANOS
    # =========================================================================
    {
        "id": "dh_01",
        "materia": "Direitos Humanos",
        "diploma": "Declaração Universal dos Direitos Humanos (1948) — Art. XI",
        "tema": "Presunção de Inocência na DUDH",
        "enunciado": (
            "Conforme o Artigo XI (11) da Declaração Universal dos Direitos Humanos de 1948, todo ser humano acusado de um ato delituoso tem o direito de ser presumido inocente até que a sua culpabilidade tenha sido provada de acordo com a lei, em:"
        ),
        "alternativas": {
            "A": "inquérito policial sigiloso, dispensada a defesa técnica.",
            "B": "julgamento público no qual lhe tenham sido asseguradas todas as garantias necessárias à sua defesa.",
            "C": "procedimento administrativo sumário instaurado pelo Poder Executivo.",
            "D": "julgamento secreto, para preservação da imagem do acusado.",
            "E": "decisão irrecorrível da autoridade policial competente.",
        },
        "correta": "B",
        "artigo_literal": "Art. XI, 1, da DUDH: 'Todo ser humano acusado de um ato delituoso tem o direito de ser presumido inocente até que a sua culpabilidade tenha sido provada de acordo com a lei, em julgamento público no qual lhe tenham sido asseguradas todas as garantias necessárias à sua defesa.'",
        "pegadinha": "A Vunesp troca 'julgamento público' por 'julgamento sigiloso/secreto'.",
    },
    {
        "id": "dh_02",
        "materia": "Direitos Humanos",
        "diploma": "Pacto de San José da Costa Rica — Art. 7º, 5",
        "tema": "Audiência de Custódia / Apresentação ao Juiz",
        "enunciado": (
            "De acordo com o Artigo 7º, item 5, da Convenção Americana sobre Direitos Humanos (Pacto de San José da Costa Rica), toda pessoa detida ou retida deve ser conduzida, sem demora, à presença de:"
        ),
        "alternativas": {
            "A": "um delegado de polícia ou de um membro do Ministério Público.",
            "B": "um juiz ou outra autoridade autorizada pela lei a exercer funções judiciais.",
            "C": "um defensor público, sendo facultativa a presença de autoridade judicial.",
            "D": "qualquer autoridade administrativa do local da prisão.",
            "E": "um conselho de direitos humanos da comarca.",
        },
        "correta": "B",
        "artigo_literal": "Art. 7º, 5, do Pacto de San José da Costa Rica: 'Toda pessoa detida ou retida deve ser conduzida, sem demora, à presença de um juiz ou outra autoridade autorizada pela lei a exercer funções judiciais e tem direito a ser julgada dentro de um prazo razoável ou a ser posta em liberdade, sem prejuízo de que prossiga o processo.'",
        "pegadinha": "Não é apenas 'juiz', o texto literal traz 'um juiz ou outra autoridade autorizada pela lei a exercer funções judiciais'.",
    },
    {
        "id": "dh_03",
        "materia": "Direitos Humanos",
        "diploma": "Pacto de San José da Costa Rica — Art. 7º, 7",
        "tema": "Prisão Civil por Dívida",
        "enunciado": (
            "Segundo a literalidade do Artigo 7º, item 7, da Convenção Americana sobre Direitos Humanos (Pacto de San José da Costa Rica), ninguém deve ser detido por dívidas. Esse princípio NÃO limita os mandados de autoridade judiciária competente expedidos em virtude de:"
        ),
        "alternativas": {
            "A": "inadimplemento de obrigação alimentar ou de depositário infiel.",
            "B": "inadimplemento de obrigação alimentar.",
            "C": "dívidas fiscais e tributárias inscritas em dívida ativa.",
            "D": "descumprimento de contrato bancário com garantia fiduciária.",
            "E": "inadimplemento de obrigação trabalhista reconhecida em sentença.",
        },
        "correta": "B",
        "artigo_literal": "Art. 7º, 7, do Pacto de San José: 'Ninguém deve ser detido por dívidas. Este princípio não limita os mandados de autoridade judiciária competente expedidos em virtude de inadimplemento de obrigação alimentar.'",
        "pegadinha": "Pegadinha clássica: a CF/88 menciona depositário infiel, mas o Pacto de San José (e a Súmula Vinculante 25 do STF) só admite prisão civil por DÍVIDA ALIMENTAR!",
    },
    # =========================================================================
    # MAIS LEI SECA (INTERCEPTAÇÃO, TEMPORÁRIA, CPP, CP)
    # =========================================================================
    {
        "id": "le_07",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 9.296/1996 (Interceptação Telefônica) — Art. 5º",
        "tema": "Prazo da Interceptação Telefônica",
        "enunciado": (
            "Nos termos do art. 5º da Lei nº 9.296/1996, a decisão judicial que autoriza a interceptação de comunicações telefônicas será fundamentada, sob pena de nulidade, indicando também a forma de execução da diligência, que não poderá exceder o prazo de:"
        ),
        "alternativas": {
            "A": "10 dias, improrrogáveis.",
            "B": "15 dias, renovável por igual tempo uma vez comprovada a indispensabilidade do meio de prova.",
            "C": "30 dias, renovável por mais 30 dias.",
            "D": "20 dias, renovável por igual período apenas nos crimes hediondos.",
            "E": "5 dias, prorrogável por igual período em caso de extrema necessidade.",
        },
        "correta": "B",
        "artigo_literal": "Art. 5º da Lei nº 9.296/1996: 'A decisão será fundamentada, sob pena de nulidade, indicando também a forma de execução da diligência, que não poderá exceder o prazo de quinze dias, renovável por igual tempo uma vez comprovada a indispensabilidade do meio de prova.'",
        "pegadinha": "A lei fala em 15 dias renovável por igual tempo (o STF admite sucessivas renovações enquanto indispensável).",
    },
    {
        "id": "le_08",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 9.296/1996 (Interceptação Telefônica) — Art. 2º",
        "tema": "Vedação à Interceptação Telefônica",
        "enunciado": (
            "Conforme dispõe expressamente o art. 2º da Lei nº 9.296/1996, NÃO será admitida a interceptação de comunicações telefônicas quando:"
        ),
        "alternativas": {
            "A": "houver indícios razoáveis da autoria ou participação em infração penal punida com reclusão.",
            "B": "o fato investigado constituir infração penal punida, no máximo, com pena de detenção.",
            "C": "a prova não puder ser feita por outros meios disponíveis.",
            "D": "houver requisição fundamentada do Ministério Público na fase de instrução criminal.",
            "E": "o crime investigado for praticado em concurso de agentes.",
        },
        "correta": "B",
        "artigo_literal": "Art. 2º, III, da Lei nº 9.296/1996: 'Não será admitida a interceptação de comunicações telefônicas quando ocorrer qualquer das seguintes hipóteses: (...) III - o fato investigado constituir infração penal punida, no máximo, com pena de detenção.'",
        "pegadinha": "Regra literal: crime punido com DETENÇÃO não admite interceptação telefônica, apenas RECLUSÃO.",
    },
    {
        "id": "le_09",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 7.960/1989 (Prisão Temporária) — Art. 2º",
        "tema": "Prazo da Prisão Temporária (Regra Geral)",
        "enunciado": (
            "Segundo o art. 2º da Lei nº 7.960/1989, a prisão temporária será decretada pelo Juiz, em face da representação da autoridade policial ou de requerimento do Ministério Público, e terá o prazo de:"
        ),
        "alternativas": {
            "A": "5 dias, prorrogável por igual período em caso de extrema e comprovada necessidade.",
            "B": "10 dias, prorrogável por igual período.",
            "C": "15 dias, prorrogável por mais 15 dias.",
            "D": "30 dias, prorrogável por igual período em qualquer crime doloso.",
            "E": "48 horas, convertida automaticamente em preventiva após esse prazo.",
        },
        "correta": "A",
        "artigo_literal": "Art. 2º da Lei nº 7.960/1989: 'A prisão temporária será decretada pelo Juiz, em face da representação da autoridade policial ou de requerimento do Ministério Público, e terá o prazo de 5 (cinco) dias, prorrogável por igual período em caso de extrema e comprovada necessidade.'",
        "pegadinha": "O Juiz NÃO pode decretar prisão temporária de ofício! Prazo geral = 5+5 dias; Hediondos = 30+30 dias.",
    },
    {
        "id": "dpp_08",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 158",
        "tema": "Exame de Corpo de Delito",
        "enunciado": (
            "Nos termos literais do art. 158 do Código de Processo Penal, quando a infração deixar vestígios, será indispensável o exame de corpo de delito, direto ou indireto, não podendo supri-lo:"
        ),
        "alternativas": {
            "A": "a prova testemunhal, em nenhuma hipótese.",
            "B": "a confissão do acusado.",
            "C": "a perícia indireta realizada por dois peritos.",
            "D": "o laudo fotográfico juntado ao inquérito policial.",
            "E": "a declaração da vítima reduzida a termo.",
        },
        "correta": "B",
        "artigo_literal": "Art. 158 do CPP: 'Quando a infração deixar vestígios, será indispensável o exame de corpo de delito, direto ou indireto, não podendo supri-lo a confissão do acusado.'",
        "pegadinha": "A confissão NUNCA supre o exame de corpo de delito; já a prova testemunhal pode suprir se os vestígios desaparecerem (art. 167 do CPP).",
    },
    {
        "id": "dp_09",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 312",
        "tema": "Peculato",
        "enunciado": (
            "Nos termos do art. 312, caput, do Código Penal, apropriar-se o funcionário público de dinheiro, valor ou qualquer outro bem móvel, público ou particular, de que tem a posse em razão do cargo, ou desviá-lo, em proveito próprio ou alheio, configura crime de:"
        ),
        "alternativas": {
            "A": "concussão.",
            "B": "prevaricação.",
            "C": "peculato.",
            "D": "emprego irregular de verbas públicas.",
            "E": "excesso de exação.",
        },
        "correta": "C",
        "artigo_literal": "Art. 312 do CP: 'Apropriar-se o funcionário público de dinheiro, valor ou qualquer outro bem móvel, público ou particular, de que tem a posse em razão do cargo, ou desviá-lo, em proveito próprio ou alheio: Pena - reclusão, de dois a doze anos, e multa.'",
        "pegadinha": "Atenção: o bem móvel pode ser PÚBLICO ou PARTICULAR (desde que o funcionário tenha a posse em razão do cargo).",
    },
    {
        "id": "dp_10",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 319",
        "tema": "Prevaricação",
        "enunciado": (
            "De acordo com o art. 319 do Código Penal, retardar ou deixar de praticar, indevidamente, ato de ofício, ou praticá-lo contra disposição expressa de lei, para satisfazer interesse ou sentimento pessoal, configura:"
        ),
        "alternativas": {
            "A": "corrupção passiva privilegiada.",
            "B": "condescendência criminosa.",
            "C": "prevaricação.",
            "D": "advocacia administrativa.",
            "E": "desobediência.",
        },
        "correta": "C",
        "artigo_literal": "Art. 319 do CP: 'Retardar ou deixar de praticar, indevidamente, ato de ofício, ou praticá-lo contra disposição expressa de lei, para satisfazer interesse ou sentimento pessoal: Pena - detenção, de três meses a um ano, e multa.'",
        "pegadinha": "Prevaricação = 'interesse ou sentimento PESSOAL'; Corrupção passiva privilegiada (art. 317, § 2º) = cedendo a pedido ou influência de OUTREM.",
    },
    # =========================================================================
    # LÍNGUA PORTUGUESA (ESTILO VUNESP)
    # =========================================================================
    {
        "id": "lp_01",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Crase",
        "tema": "Emprego do Sinal Indicativo de Crase",
        "enunciado": (
            "Assinale a alternativa em que o sinal indicativo de crase está empregado CORRETAMENTE, segundo a norma-padrão cobrada pela banca Vunesp:"
        ),
        "alternativas": {
            "A": "O investigador entregou o relatório à autoridade policial.",
            "B": "Os candidatos começaram à estudar cedo para o concurso.",
            "C": "O delegado referiu-se à todos os presentes na reunião.",
            "D": "A equipe saiu da delegacia às pressas, dirigindo-se à uma ocorrência.",
            "E": "Ficamos frente à frente durante o depoimento.",
        },
        "correta": "A",
        "artigo_literal": "Regra de Crase: ocorre fusão da preposição 'a' (exigida por entregar) + artigo 'a' (antes de 'autoridade policial').",
        "pegadinha": "Nunca há crase antes de verbo (B), pronome indefinido 'todos' (C), artigo indefinido 'uma' (D) ou palavras repetidas (E).",
    },
    {
        "id": "lp_02",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Concordância Verbal",
        "tema": "Verbos Impessoais (Haver e Fazer)",
        "enunciado": (
            "Assinale a alternativa em que a concordância verbal está em CONFORMIDADE com a norma-padrão:"
        ),
        "alternativas": {
            "A": "Haviam muitas provas armazenadas no setor de perícia.",
            "B": "Fazem dois anos que o último edital da PC-SP foi publicado.",
            "C": "Deve haver boas razões para o arquivamento do procedimento.",
            "D": "Existia diversos indícios relevantes nos autos do inquérito.",
            "E": "Houveram reclamações sobre a demora no atendimento.",
        },
        "correta": "C",
        "artigo_literal": "Verbo 'haver' no sentido de existir (e seus auxiliares, como 'dever haver') é impessoal e fica na 3ª pessoa do singular. 'Existir' concorda normalmente.",
        "pegadinha": "Campeã da Vunesp: 'Deve haver' (singular) x 'Devem existir' (plural); 'Faz dois anos' (tempo decorrido = singular).",
    },
    {
        "id": "lp_03",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Regência Verbal",
        "tema": "Regência de Assistir, Visar e Obedecer",
        "enunciado": (
            "De acordo com a norma-padrão de regência verbal, assinale a frase CORRETA:"
        ),
        "alternativas": {
            "A": "O escrivão assistiu o depoimento sem fazer interrupções.",
            "B": "Os servidores obedecem o regulamento interno da corporação.",
            "C": "O investigador aspira o cargo de delegado titular.",
            "D": "Todos devem obedecer às normas estabelecidas no edital.",
            "E": "A testemunha preferiu mais ficar em silêncio do que responder.",
        },
        "correta": "D",
        "artigo_literal": "'Obedecer' e 'desobedecer' são transitivos indiretos (exigem preposição 'a': obedecer ÀS normas).",
        "pegadinha": "Assistir (ver) = 'ao'; Aspirar (desejar) = 'a'; Preferir = 'preferir X a Y' (nunca 'mais... do que').",
    },
    {
        "id": "lp_04",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Colocação Pronominal",
        "tema": "Próclise com Palavras Atrativas",
        "enunciado": (
            "Assinale a alternativa em que a colocação do pronome oblíquo átono atende à norma-padrão:"
        ),
        "alternativas": {
            "A": "Me entregaram o ofício antes do início do expediente.",
            "B": "Não entregou-se o documento dentro do prazo legal.",
            "C": "Nunca se soube quem deixou a porta aberta.",
            "D": "Quando o réu apresentou-se, o juiz iniciou a audiência.",
            "E": "Em tratando-se de crime hediondo, o prazo é maior.",
        },
        "correta": "C",
        "artigo_literal": "Palavras negativas ('não', 'nunca') e conjunções subordinativas ('quando') atraem o pronome para antes do verbo (próclise).",
        "pegadinha": "Não se inicia frase com pronome átono (A); 'não' (B) e 'quando' (D) exigem próclise; 'Em + se + gerúndio' exige próclise ('Em se tratando').",
    },
    {
        "id": "lp_05",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Pontuação",
        "tema": "Uso da Vírgula",
        "enunciado": (
            "Assinale a alternativa em que a pontuação está integralmente CORRETA:"
        ),
        "alternativas": {
            "A": "O delegado de polícia, determinou a instauração do inquérito.",
            "B": "Durante a madrugada, a equipe cumpriu o mandado judicial.",
            "C": "O escrivão entregou, os autos ao juiz competente.",
            "D": "Os candidatos que estudaram com constância, serão aprovados.",
            "E": "A testemunha afirmou, que não reconheceu o suspeito.",
        },
        "correta": "B",
        "artigo_literal": "Adjunto adverbial deslocado no início da oração ('Durante a madrugada,') deve ser separado por vírgula.",
        "pegadinha": "A Vunesp adora separar sujeito do verbo (A, D) ou verbo do complemento (C, E) com uma vírgula proibida.",
    },
    {
        "id": "lp_06",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Voz Passiva",
        "tema": "Transposição de Voz Ativa para Passiva",
        "enunciado": (
            "Transpondo-se a frase 'O perito analisou os vestígios' para a voz passiva analítica, obtém-se corretamente:"
        ),
        "alternativas": {
            "A": "Os vestígios eram analisados pelo perito.",
            "B": "Os vestígios foram analisados pelo perito.",
            "C": "Os vestígios tinham sido analisados pelo perito.",
            "D": "Os vestígios serão analisados pelo perito.",
            "E": "Os vestígios seriam analisados pelo perito.",
        },
        "correta": "B",
        "artigo_literal": "Na transposição para a voz passiva, o verbo auxiliar 'ser' mantém exatamente o mesmo tempo e modo do verbo principal ('analisou' = pretérito perfeito -> 'foram analisados').",
        "pegadinha": "Confira sempre o tempo verbal: analisou (pret. perfeito) -> foram analisados (e nunca 'eram').",
    },
    # =========================================================================
    # INFORMÁTICA (ESTILO VUNESP)
    # =========================================================================
    {
        "id": "inf_01",
        "materia": "Informática",
        "diploma": "Windows 10/11 & Navegadores — Atalhos",
        "tema": "Atalhos Clássicos da Vunesp",
        "enunciado": (
            "No Microsoft Windows 10/11 (Explorador de Arquivos) e nos navegadores Google Chrome / Edge, o atalho de teclado padrão para abrir o Histórico de navegação no navegador é:"
        ),
        "alternativas": {
            "A": "Ctrl + J",
            "B": "Ctrl + H",
            "C": "Ctrl + D",
            "D": "Ctrl + T",
            "E": "Ctrl + Shift + N",
        },
        "correta": "B",
        "artigo_literal": "Chrome/Edge: Ctrl+H (Histórico), Ctrl+J (Downloads), Ctrl+D (Favoritos), Ctrl+T (Nova guia), Ctrl+Shift+N (Janela anônima no Chrome).",
        "pegadinha": "Não confunda com o Word em português: no Word BR, Ctrl+H substitui texto (Localizar e Substituir).",
    },
    {
        "id": "inf_02",
        "materia": "Informática",
        "diploma": "Microsoft Excel — Fórmulas",
        "tema": "Função SE e CONT.SE",
        "enunciado": (
            "Em uma planilha do Microsoft Excel (em português), a célula A1 contém 15, A2 contém 25 e A3 contém 10. Qual será o resultado da fórmula =SE(SOMA(A1:A3)>=50;\"Aprovado\";\"Revisar\")?"
        ),
        "alternativas": {
            "A": "Revisar",
            "B": "Aprovado",
            "C": "50",
            "D": "#NOME?",
            "E": "VERDADEIRO",
        },
        "correta": "B",
        "artigo_literal": "SOMA(A1:A3) = 15 + 25 + 10 = 50. Como 50 >= 50 é VERDADEIRO, a função SE retorna o segundo argumento: 'Aprovado'.",
        "pegadinha": "A Vunesp testa bastante sinais de >= vs > (se fosse >50 daria 'Revisar').",
    },
    {
        "id": "inf_03",
        "materia": "Informática",
        "diploma": "Segurança da Informação — Malwares",
        "tema": "Ransomware vs. Phishing vs. Trojan",
        "enunciado": (
            "Um tipo de código malicioso que torna inacessíveis os dados armazenados em um equipamento, geralmente usando criptografia, e que exige pagamento de resgate para restabelecer o acesso ao usuário é denominado:"
        ),
        "alternativas": {
            "A": "Keylogger.",
            "B": "Adware.",
            "C": "Ransomware.",
            "D": "Spyware.",
            "E": "Rootkit.",
        },
        "correta": "C",
        "artigo_literal": "Definição oficial (CERT.br): Ransomware é o malware que criptografa dados/sistemas e exige resgate (ransom) pela chave de descriptografia.",
        "pegadinha": "Keylogger captura teclas digitadas; Trojan (Cavalo de Troia) entra disfarçado de programa legítimo.",
    },
    {
        "id": "inf_04",
        "materia": "Informática",
        "diploma": "Redes e E-mail — Protocolos",
        "tema": "Protocolos de Envio e Recebimento de E-mail",
        "enunciado": (
            "No funcionamento padrão do correio eletrônico, o protocolo utilizado especificamente para o ENVIO (saída) de mensagens de e-mail entre cliente e servidor é o:"
        ),
        "alternativas": {
            "A": "IMAP.",
            "B": "POP3.",
            "C": "SMTP.",
            "D": "HTTP.",
            "E": "FTP.",
        },
        "correta": "C",
        "artigo_literal": "SMTP (Simple Mail Transfer Protocol) = envio de e-mails ('Sua Mensagem Tá Partindo'). POP3 e IMAP = recebimento.",
        "pegadinha": "IMAP sincroniza e mantém mensagens no servidor; POP3 por padrão baixa para o dispositivo e apaga do servidor.",
    },
    {
        "id": "inf_05",
        "materia": "Informática",
        "diploma": "Microsoft Word — Atalhos (PT-BR)",
        "tema": "Atalhos de Edição no Word em Português",
        "enunciado": (
            "No Microsoft Word (versão em português), os atalhos de teclado utilizados respectivamente para APLICAR NEGRITO, SALVAR o documento e DESFAZER a última ação são:"
        ),
        "alternativas": {
            "A": "Ctrl+B, Ctrl+S e Ctrl+Z.",
            "B": "Ctrl+N, Ctrl+B e Ctrl+Z.",
            "C": "Ctrl+N, Ctrl+S e Ctrl+Y.",
            "D": "Ctrl+I, Ctrl+B e Ctrl+X.",
            "E": "Ctrl+N, Ctrl+B e Ctrl+R.",
        },
        "correta": "B",
        "artigo_literal": "No Word em português: Ctrl+N (Negrito), Ctrl+B (Salvar — 'B' de Bota pra salvar), Ctrl+Z (Desfazer), Ctrl+O (Novo documento).",
        "pegadinha": "Pegadinha clássica da Vunesp: em português, Ctrl+S é SUBLINHADO (não Salvar!), e Ctrl+N é NEGRITO (não Novo!).",
    },
    {
        "id": "inf_06",
        "materia": "Informática",
        "diploma": "Segurança da Informação — Phishing e Firewall",
        "tema": "Engenharia Social (Phishing)",
        "enunciado": (
            "A técnica de fraude eletrônica que utiliza mensagens falsas (por e-mail, SMS ou aplicativos) imitando instituições legítimas para enganar a vítima e capturar senhas ou dados bancários é chamada de:"
        ),
        "alternativas": {
            "A": "Firewall.",
            "B": "Phishing.",
            "C": "Backup diferencial.",
            "D": "Cookie de sessão.",
            "E": "Worm.",
        },
        "correta": "B",
        "artigo_literal": "Phishing = 'pescar' dados confidenciais por meio de páginas ou mensagens falsas (engenharia social).",
        "pegadinha": "Worm é um programa que se propaga automaticamente pela rede explorando vulnerabilidades, sem precisar de arquivo hospedeiro.",
    },
    # =========================================================================
    # RACIOCÍNIO LÓGICO (ESTILO VUNESP)
    # =========================================================================
    {
        "id": "rlm_01",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica Proposicional — Negação",
        "tema": "Negação da Condicional (Se... então...)",
        "enunciado": (
            "Uma negação lógica para a proposição 'Se o candidato estuda lei seca, então ele acerta mais questões' é:"
        ),
        "alternativas": {
            "A": "Se o candidato não estuda lei seca, então ele não acerta mais questões.",
            "B": "O candidato não estuda lei seca e não acerta mais questões.",
            "C": "O candidato estuda lei seca e não acerta mais questões.",
            "D": "Se o candidato acerta mais questões, então ele estuda lei seca.",
            "E": "O candidato não estuda lei seca ou acerta mais questões.",
        },
        "correta": "C",
        "artigo_literal": "Negação de (P -> Q): mantém a primeira E nega a segunda (P ^ ~Q). Mnemônico: MANÉ (MAntém e NEga).",
        "pegadinha": "A negação do 'Se... então' NUNCA é outro 'Se... então'! Ela vira uma conjunção ('e').",
    },
    {
        "id": "rlm_02",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica Proposicional — Equivalência",
        "tema": "Equivalência Contrapositiva",
        "enunciado": (
            "Uma afirmação logicamente EQUIVALENTE a 'Se chover hoje, então não haverá patrulhamento a pé' é:"
        ),
        "alternativas": {
            "A": "Se não chover hoje, então haverá patrulhamento a pé.",
            "B": "Se houver patrulhamento a pé, então não choveu hoje.",
            "C": "Chove hoje e há patrulhamento a pé.",
            "D": "Se não houver patrulhamento a pé, então choveu hoje.",
            "E": "Não chove hoje e não há patrulhamento a pé.",
        },
        "correta": "B",
        "artigo_literal": "Equivalência contrapositiva de (P -> Q): (~Q -> ~P). Inverte a ordem e nega as duas partes.",
        "pegadinha": "Atenção à negação de '~Q' ('não haverá'): negar duas vezes vira afirmação ('haverá patrulhamento a pé').",
    },
    {
        "id": "rlm_03",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica Proposicional — Leis de De Morgan",
        "tema": "Negação da Conjunção (E)",
        "enunciado": (
            "A negação lógica da proposição 'Pedro é investigador e Maria é escrivã' é:"
        ),
        "alternativas": {
            "A": "Pedro não é investigador e Maria não é escrivã.",
            "B": "Pedro não é investigador ou Maria não é escrivã.",
            "C": "Se Pedro não é investigador, então Maria não é escrivã.",
            "D": "Pedro é escrivão e Maria é investigadora.",
            "E": "Ou Pedro é investigador ou Maria é escrivã.",
        },
        "correta": "B",
        "artigo_literal": "Lei de De Morgan: ~(P ^ Q) <=> (~P v ~Q). Nega as duas partes e troca 'E' por 'OU'.",
        "pegadinha": "A maioria erra mantendo o 'e' (alternativa A).",
    },
    {
        "id": "rlm_04",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica de Primeira Ordem — Quantificadores",
        "tema": "Negação de 'Todo'",
        "enunciado": (
            "A negação lógica da afirmação 'Todo policial civil é pontual' é:"
        ),
        "alternativas": {
            "A": "Nenhum policial civil é pontual.",
            "B": "Todo policial civil não é pontual.",
            "C": "Existe pelo menos um policial civil que não é pontual.",
            "D": "Algum policial civil é pontual.",
            "E": "Quem é pontual não é policial civil.",
        },
        "correta": "C",
        "artigo_literal": "Negação de 'Todo A é B': 'Existe pelo menos um A que não é B' (ou 'Algum A não é B' / 'Pelo menos um A não é B').",
        "pegadinha": "NUNCA negue 'Todo' usando 'Nenhum'!",
    },
    {
        "id": "rlm_05",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica de Primeira Ordem — Quantificadores",
        "tema": "Negação de 'Algum'",
        "enunciado": (
            "A negação lógica da proposição 'Algum processo está arquivado' é:"
        ),
        "alternativas": {
            "A": "Algum processo não está arquivado.",
            "B": "Todo processo está arquivado.",
            "C": "Nenhum processo está arquivado.",
            "D": "Pelo menos um processo está arquivado.",
            "E": "Nem todo processo está arquivado.",
        },
        "correta": "C",
        "artigo_literal": "Negação de 'Algum A é B': 'Nenhum A é B' (ou 'Todo A não é B').",
        "pegadinha": "Cuidado: negar 'Algum está' não é 'Algum não está' (ambas podem ser verdadeiras ao mesmo tempo!).",
    },
    {
        "id": "rlm_06",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Sequências Lógicas Vunesp",
        "tema": "Padrões Numéricos",
        "enunciado": (
            "Considere a sequência numérica: 3, 7, 15, 31, 63, ... Mantendo-se o mesmo padrão lógico de formação, o próximo termo dessa sequência é:"
        ),
        "alternativas": {
            "A": "95",
            "B": "125",
            "C": "127",
            "D": "129",
            "E": "131",
        },
        "correta": "C",
        "artigo_literal": "Regra: cada termo é o dobro do anterior somado com 1 (3×2+1=7, 7×2+1=15, 15×2+1=31, 31×2+1=63, 63×2+1=127). Também equivale a somar +4, +8, +16, +32, +64.",
        "pegadinha": "Sempre confira as diferenças entre termos consecutivos (4, 8, 16, 32...) — resolve 80% das sequências da Vunesp.",
    },
    # =========================================================================
    # EXPANSÃO PARA 100 QUESTÕES — LEI SECA + VUNESP PC-SP
    # =========================================================================
    {
        "id": "dp_11",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 25",
        "tema": "Legítima Defesa",
        "enunciado": (
            "Nos termos do art. 25 do Código Penal, entende-se em legítima defesa quem, usando moderadamente dos meios necessários, repele:"
        ),
        "alternativas": {
            "A": "agressão justa, atual ou futura, a direito próprio apenas.",
            "B": "injusta agressão, atual ou iminente, a direito seu ou de outrem.",
            "C": "qualquer agressão, ainda que passada, a direito seu ou de terceiro.",
            "D": "injusta agressão, exclusivamente atual, não se admitindo reação contra agressão iminente.",
            "E": "agressão injusta, atual ou iminente, usando quaisquer meios disponíveis, independentemente de moderação.",
        },
        "correta": "B",
        "artigo_literal": "Art. 25 do CP: 'Entende-se em legítima defesa quem, usando moderadamente dos meios necessários, repele injusta agressão, atual ou iminente, a direito seu ou de outrem.'",
        "pegadinha": "Estado de necessidade exige perigo ATUAL (não inclui iminente na letra da lei); legítima defesa abrange agressão ATUAL ou IMINENTE.",
    },
    {
        "id": "dp_12",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 21",
        "tema": "Erro sobre a Ilicitude do Fato (Erro de Proibição)",
        "enunciado": (
            "De acordo com o art. 21 do Código Penal, o desconhecimento da lei é inescusável. O erro sobre a ilicitude do fato, se inevitável, isenta de pena; se evitável, poderá diminuí-la de:"
        ),
        "alternativas": {
            "A": "um sexto a um terço.",
            "B": "um a dois terços.",
            "C": "um terço até a metade.",
            "D": "metade a dois terços.",
            "E": "um sexto até a metade.",
        },
        "correta": "A",
        "artigo_literal": "Art. 21 do CP: 'O erro sobre a ilicitude do fato, se inevitável, isenta de pena; se evitável, poderá diminuí-la de um sexto a um terço.'",
        "pegadinha": "Erro de proibição evitável = diminui de 1/6 a 1/3 (não confunda com tentativa, que é de 1/3 a 2/3!).",
    },
    {
        "id": "dp_13",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 29",
        "tema": "Concurso de Pessoas",
        "enunciado": (
            "Segundo a redação literal do art. 29, § 1º, do Código Penal, se a participação no crime for de menor importância, a pena pode ser diminuída de:"
        ),
        "alternativas": {
            "A": "um sexto a um terço.",
            "B": "um a dois terços.",
            "C": "um terço até a metade.",
            "D": "metade.",
            "E": "um quarto a metade.",
        },
        "correta": "A",
        "artigo_literal": "Art. 29, § 1º, do CP: 'Se a participação for de menor importância, a pena pode ser diminuída de um sexto a um terço.'",
        "pegadinha": "Participação de menor importância: diminuição de 1/6 a 1/3. Se quis participar de crime menos grave (§ 2º): aplica-se a pena do crime menos grave (aumentada até metade se previsível o resultado mais grave).",
    },
    {
        "id": "dp_14",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 157, § 2º e § 2º-A",
        "tema": "Roubo Majorado",
        "enunciado": (
            "De acordo com o art. 157, § 2º-A, inciso I, do Código Penal, no crime de roubo, a pena aumenta-se de 2/3 (dois terços) se:"
        ),
        "alternativas": {
            "A": "há o concurso de duas ou mais pessoas.",
            "B": "a violência ou ameaça é exercida com emprego de arma branca.",
            "C": "a violência ou ameaça é exercida com emprego de arma de fogo.",
            "D": "a vítima está em serviço de transporte de valores e o agente conhece tal circunstância.",
            "E": "a subtração for de veículo automotor que venha a ser transportado para outro Estado.",
        },
        "correta": "C",
        "artigo_literal": "Art. 157, § 2º-A, I, do CP: 'A pena aumenta-se de 2/3 (dois terços): I - se a violência ou ameaça é exercida com emprego de arma de fogo;'",
        "pegadinha": "Arma branca aumenta de 1/3 até metade (§ 2º, VII); Arma de fogo de uso permitido aumenta de 2/3 (§ 2º-A, I); Arma de fogo de uso restrito ou proibido aplica-se em DOBRO (§ 2º-B).",
    },
    {
        "id": "dp_15",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 171",
        "tema": "Estelionato",
        "enunciado": (
            "Nos termos do art. 171 do Código Penal, obter, para si ou para outrem, vantagem ilícita, em prejuízo alheio, induzindo ou mantendo alguém em erro, mediante artifício, ardil, ou qualquer outro meio fraudulento, configura crime de estelionato. Segundo o § 5º do mesmo artigo, em regra, o estelionato somente se procede mediante:"
        ),
        "alternativas": {
            "A": "ação penal pública incondicionada.",
            "B": "queixa-crime exclusiva do ofendido.",
            "C": "representação, salvo hipóteses legais específicas (como vítima Administração Pública, criança ou adolescente, pessoa com deficiência mental, maior de 70 anos ou incapaz).",
            "D": "requisição do Ministro da Justiça.",
            "E": "ação penal privada subsidiária da pública.",
        },
        "correta": "C",
        "artigo_literal": "Art. 171, § 5º, do CP: 'Somente se procede mediante representação, salvo se a vítima for: I - a Administração Pública, direta ou indireta; II - criança ou adolescente; III - pessoa com deficiência mental; ou IV - maior de 70 (setenta) anos de idade ou incapaz.'",
        "pegadinha": "Atenção à idade na exceção do estelionato: maior de 70 ANOS (e não 60 anos!).",
    },
    {
        "id": "dp_16",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 316",
        "tema": "Concussão",
        "enunciado": (
            "Nos exatos termos do art. 316, caput, do Código Penal, exige-se para a configuração do crime de concussão a conduta de:"
        ),
        "alternativas": {
            "A": "solicitar ou receber vantagem indevida.",
            "B": "exigir, para si ou para outrem, direta ou indiretamente, ainda que fora da função ou antes de assumi-la, mas em razão dela, vantagem indevida.",
            "C": "oferecer ou prometer vantagem indevida a funcionário público.",
            "D": "apropriar-se de bem móvel de que tem a posse em razão do cargo.",
            "E": "deixar de responsabilizar subordinado que cometeu infração no exercício do cargo.",
        },
        "correta": "B",
        "artigo_literal": "Art. 316 do CP: 'Exigir, para si ou para outrem, direta ou indiretamente, ainda que fora da função ou antes de assumi-la, mas em razão dela, vantagem indevida: Pena - reclusão, de 2 (dois) a 12 (doze) anos, e multa.'",
        "pegadinha": "Verbo nuclear da concussão = EXIGIR (a pena hoje é de 2 a 12 anos, igualada à corrupção passiva pelo Pacote Anticrime).",
    },
    {
        "id": "dp_17",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 299",
        "tema": "Falsidade Ideológica",
        "enunciado": (
            "De acordo com o art. 299 do Código Penal, omitir, em documento público ou particular, declaração que dele devia constar, ou nele inserir ou fazer inserir declaração falsa ou diversa da que devia ser escrita, com o fim de prejudicar direito, criar obrigação ou alterar a verdade sobre fato juridicamente relevante, configura:"
        ),
        "alternativas": {
            "A": "falsificação de documento público.",
            "B": "falsificação de documento particular.",
            "C": "falsidade ideológica.",
            "D": "uso de documento falso.",
            "E": "certidão ou atestado ideologicamente falso.",
        },
        "correta": "C",
        "artigo_literal": "Art. 299 do CP: 'Omitir, em documento público ou particular, declaração que dele devia constar, ou nele inserir ou fazer inserir declaração falsa ou diversa da que devia ser escrita, com o fim de prejudicar direito, criar obrigação ou alterar a verdade sobre fato juridicamente relevante:'",
        "pegadinha": "Na falsidade ideológica o documento é materialmente verdadeiro, mas o CONTEÚDO (ideia) é falso.",
    },
    {
        "id": "dp_18",
        "materia": "Direito Penal",
        "diploma": "Código Penal — Art. 107",
        "tema": "Extinção da Punibilidade",
        "enunciado": (
            "Nos termos do art. 107 do Código Penal, NÃO constitui causa expressa de extinção da punibilidade:"
        ),
        "alternativas": {
            "A": "a morte do agente.",
            "B": "a anistia, graça ou indulto.",
            "C": "a retroatividade de lei que não mais considera o fato como criminoso.",
            "D": "a prescrição, decadência ou perempção.",
            "E": "a confissão espontânea do réu perante a autoridade policial.",
        },
        "correta": "E",
        "artigo_literal": "Art. 107 do CP lista: morte do agente; anistia, graça ou indulto; abolitio criminis; prescrição, decadência ou perempção; renúncia do direito de queixa ou perdão aceito; retratação do agente quando a lei admite; perdão judicial nos casos previstos em lei.",
        "pegadinha": "Confissão espontânea é atenuante genérica (art. 65, III, 'd'), jamais causa de extinção da punibilidade.",
    },
    {
        "id": "dpp_09",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 20",
        "tema": "Sigilo no Inquérito Policial",
        "enunciado": (
            "Conforme dispõe expressamente o art. 20 do Código de Processo Penal, a autoridade assegurará no inquérito:"
        ),
        "alternativas": {
            "A": "a ampla publicidade de todos os atos investigatórios à imprensa.",
            "B": "o sigilo necessário à elucidação do fato ou exigido pelo interesse da sociedade.",
            "C": "o acesso irrestrito de qualquer cidadão aos autos em andamento.",
            "D": "a incomunicabilidade do indiciado por até 10 dias, independentemente de ordem judicial.",
            "E": "a impossibilidade de o advogado ter acesso aos elementos de prova já documentados.",
        },
        "correta": "B",
        "artigo_literal": "Art. 20 do CPP: 'A autoridade assegurará no inquérito o sigilo necessário à elucidação do fato ou exigido pelo interesse da sociedade.'",
        "pegadinha": "Atenção à Súmula Vinculante 14 do STF: o sigilo não atinge o defensor quanto aos elementos de prova JÁ DOCUMENTADOS nos autos.",
    },
    {
        "id": "dpp_10",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 38",
        "tema": "Prazo Decadencial da Queixa e da Representação",
        "enunciado": (
            "Nos termos do art. 38 do Código de Processo Penal, salvo disposição em contrário, o ofendido, ou seu representante legal, decairá no direito de queixa ou de representação, se não o exercer dentro do prazo de:"
        ),
        "alternativas": {
            "A": "3 meses, contado da data do fato criminoso.",
            "B": "6 meses, contado do dia em que vier a saber quem é o autor do crime, ou, no caso do art. 29, do dia em que se esgotar o prazo para o oferecimento da denúncia.",
            "C": "1 ano, contado da instauração do inquérito policial.",
            "D": "6 meses, contado exclusivamente da data da consumação do delito.",
            "E": "30 dias, prorrogável por igual período.",
        },
        "correta": "B",
        "artigo_literal": "Art. 38 do CPP: 'Salvo disposição em contrário, o ofendido, ou seu representante legal, decairá no direito de queixa ou de representação, se não o exercer dentro do prazo de seis meses, contado do dia em que vier a saber quem é o autor do crime...'",
        "pegadinha": "O termo inicial dos 6 meses NÃO é a data do crime, mas o dia em que o ofendido VIER A SABER quem é o autor do crime.",
    },
    {
        "id": "dpp_11",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 70",
        "tema": "Competência Territorial",
        "enunciado": (
            "De acordo com o caput do art. 70 do Código de Processo Penal, a competência será, de regra, determinada pelo:"
        ),
        "alternativas": {
            "A": "domicílio ou residência do réu.",
            "B": "lugar em que se consumar a infração, ou, no caso de tentativa, pelo lugar em que for praticado o último ato de execução.",
            "C": "lugar da ação ou omissão, independentemente do local da consumação.",
            "D": "domicílio da vítima.",
            "E": "local onde foi lavrado o boletim de ocorrência.",
        },
        "correta": "B",
        "artigo_literal": "Art. 70 do CPP: 'A competência será, de regra, determinada pelo lugar em que se consumar a infração, ou, no caso de tentativa, pelo lugar em que for praticado o último ato de execução.' (Teoria do Resultado).",
        "pegadinha": "Não confunda o art. 6º do CP (Ubiquidade, para crimes internacionais) com o art. 70 do CPP (Resultado, para competência interna).",
    },
    {
        "id": "dpp_12",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 186",
        "tema": "Interrogatório e Direito ao Silêncio",
        "enunciado": (
            "Segundo o parágrafo único do art. 186 do Código de Processo Penal, o silêncio do acusado durante o interrogatório:"
        ),
        "alternativas": {
            "A": "importará confissão tácita quanto aos fatos narrados na denúncia.",
            "B": "não importará confissão, mas poderá constituir elemento para a formação do convencimento do juiz em prejuízo da defesa.",
            "C": "não importará confissão e não poderá ser interpretado em prejuízo da defesa.",
            "D": "autoriza a decretação imediata de sua prisão preventiva.",
            "E": "dispensa a presença de defensor técnico no restante do processo.",
        },
        "correta": "C",
        "artigo_literal": "Art. 186, parágrafo único, do CPP: 'O silêncio, que não importará em confissão, não poderá ser interpretado em prejuízo da defesa.'",
        "pegadinha": "A Vunesp troca o final do parágrafo dizendo que 'poderá ser usado para formar o convencimento do juiz'.",
    },
    {
        "id": "dpp_13",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 312",
        "tema": "Requisitos da Prisão Preventiva",
        "enunciado": (
            "Conforme o caput do art. 312 do Código de Processo Penal, a prisão preventiva poderá ser decretada como garantia da ordem pública, da ordem econômica, por conveniência da instrução criminal ou para assegurar a aplicação da lei penal, quando houver prova da existência do crime e indício suficiente de autoria e de:"
        ),
        "alternativas": {
            "A": "perigo gerado pelo estado de liberdade do imputado.",
            "B": "gravidade abstrata do delito praticado.",
            "C": "clamor público noticiado pelos meios de comunicação.",
            "D": "reincidência específica em contravenção penal.",
            "E": "confissão extrajudicial na fase de inquérito.",
        },
        "correta": "A",
        "artigo_literal": "Art. 312 do CPP (redação da Lei 13.964/2019): '...quando houver prova da existência do crime e indício suficiente de autoria e de perigo gerado pelo estado de liberdade do imputado.'",
        "pegadinha": "O Pacote Anticrime acrescentou expressamente a exigência de 'perigo gerado pelo estado de liberdade do imputado' (periculum libertatis).",
    },
    {
        "id": "dpp_14",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 322",
        "tema": "Fiança Concedida pela Autoridade Policial",
        "enunciado": (
            "Nos termos do art. 322, caput, do Código de Processo Penal, a autoridade policial somente poderá conceder fiança nos casos de infração cuja pena privativa de liberdade máxima:"
        ),
        "alternativas": {
            "A": "não seja superior a 2 anos.",
            "B": "não seja superior a 4 anos.",
            "C": "seja inferior a 4 anos.",
            "D": "não seja superior a 5 anos.",
            "E": "seja de detenção, qualquer que seja o máximo da pena.",
        },
        "correta": "B",
        "artigo_literal": "Art. 322 do CPP: 'A autoridade policial somente poderá conceder fiança nos casos de infração cuja pena privativa de liberdade máxima não seja superior a 4 (quatro) anos.'",
        "pegadinha": "Atenção ao termo 'NÃO SEJA SUPERIOR a 4 anos' (ou seja, inclui exatamente 4 anos! A Vunesp troca por 'inferior a 4 anos').",
    },
    {
        "id": "dpp_15",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 226",
        "tema": "Reconhecimento de Pessoas",
        "enunciado": (
            "De acordo com o art. 226, inciso II, do Código de Processo Penal, quando houver necessidade de fazer-se o reconhecimento de pessoa, a pessoa, cujo reconhecimento se pretender, será colocada, se possível, ao lado de:"
        ),
        "alternativas": {
            "A": "outras que com ela tiverem qualquer semelhança, convidando-se quem tiver de fazer o reconhecimento a apontá-la.",
            "B": "outras escolhidas aleatoriamente, ainda que sem qualquer semelhança física.",
            "C": "ao menos cinco pessoas do sexo oposto.",
            "D": "seus familiares diretos, para evitar erro judiciário.",
            "E": "agentes policiais uniformizados.",
        },
        "correta": "A",
        "artigo_literal": "Art. 226, II, do CPP: 'a pessoa, cujo reconhecimento se pretender, será colocada, se possível, ao lado de outras que com ela tiverem qualquer semelhança, convidando-se quem tiver de fazer o reconhecimento a apontá-la;'",
        "pegadinha": "Antes desse momento (inciso I), quem vai reconhecer deve DESCREVER a pessoa que deva ser reconhecida.",
    },
    {
        "id": "dpp_16",
        "materia": "Direito Processual Penal",
        "diploma": "Código de Processo Penal — Art. 10, § 3º",
        "tema": "Diligências Complementares no IP",
        "enunciado": (
            "Segundo o § 3º do art. 10 do Código de Processo Penal, quando o fato for de difícil elucidação, e o indiciado estiver solto, a autoridade poderá requerer ao juiz a devolução dos autos, para ulteriores diligências, que serão realizadas no prazo marcado pelo juiz."
        ),
        "alternativas": {
            "A": "Correto, aplicando-se exatamente nos casos em que o indiciado estiver solto e o fato for de difícil elucidação.",
            "B": "Incorreto, pois a devolução para ulteriores diligências só é permitida se o indiciado estiver preso.",
            "C": "Incorreto, pois cabe exclusivamente ao delegado prorrogar o prazo sem autorização judicial.",
            "D": "Incorreto, pois a lei proíbe qualquer devolução dos autos após o relatório inicial.",
            "E": "Incorreto, pois esse prazo será fixado exclusivamente pelo escrivão do inquérito.",
        },
        "correta": "A",
        "artigo_literal": "Art. 10, § 3º, do CPP: 'Quando o fato for de difícil elucidação, e o indiciado estiver solto, a autoridade poderá requerer ao juiz a devolução dos autos, para ulteriores diligências, que serão realizadas no prazo marcado pelo juiz.'",
        "pegadinha": "Só cabe essa devolução com prazo marcado pelo juiz quando o indiciado estiver SOLTO.",
    },
    {
        "id": "le_10",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 11.343/2006 (Lei de Drogas) — Art. 33, § 4º",
        "tema": "Tráfico Privilegiado",
        "enunciado": (
            "Nos termos do art. 33, § 4º, da Lei nº 11.343/2006, nos delitos definidos no caput e no § 1º desse artigo, as penas poderão ser reduzidas de um sexto a dois terços, desde que o agente seja:"
        ),
        "alternativas": {
            "A": "primário, de bons antecedentes, não se dedique às atividades criminosas nem integre organização criminosa.",
            "B": "primário apenas, ainda que integre organização criminosa.",
            "C": "reincidente em crime culposo, de bons antecedentes, e confesse o crime.",
            "D": "primário, menor de 21 anos e possua residência fixa.",
            "E": "colaborador da justiça, independentemente de bons antecedentes.",
        },
        "correta": "A",
        "artigo_literal": "Art. 33, § 4º, da Lei 11.343/06: redução de 1/6 a 2/3, desde que: 1) primário; 2) bons antecedentes; 3) não se dedique às atividades criminosas; 4) nem integre organização criminosa.",
        "pegadinha": "São 4 requisitos CUMULATIVOS. Atenção à fração de redução: 1/6 a 2/3.",
    },
    {
        "id": "le_11",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 11.343/2006 (Lei de Drogas) — Art. 28, § 2º",
        "tema": "Distinção entre Usuário e Traficante",
        "enunciado": (
            "Conforme o art. 28, § 2º, da Lei nº 11.343/2006, para determinar se a droga destinava-se a consumo pessoal, o juiz atenderá à natureza e à quantidade da substância apreendida, ao local e às condições em que se desenvolveu a ação, às circunstâncias sociais e pessoais, bem como à conduta e aos:"
        ),
        "alternativas": {
            "A": "rendimentos mensais declarados pelo agente.",
            "B": "antecedentes do agente.",
            "C": "vínculos familiares do agente apenas.",
            "D": "laudos psiquiátricos prévios do agente.",
            "E": "depoimentos exclusivos dos policiais condutores.",
        },
        "correta": "B",
        "artigo_literal": "Art. 28, § 2º, da Lei 11.343/06: '...o juiz atenderá à natureza e à quantidade da substância apreendida, ao local e às condições em que se desenvolveu a ação, às circunstâncias sociais e pessoais, bem como à conduta e aos antecedentes do agente.'",
        "pegadinha": "Memorize os critérios do § 2º: natureza, quantidade, local/condições, circunstâncias sociais/pessoais, conduta e ANTECEDENTES do agente.",
    },
    {
        "id": "le_12",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 11.340/2006 (Maria da Penha) — Art. 17",
        "tema": "Vedação de Penas Pecuniárias",
        "enunciado": (
            "De acordo com o art. 17 da Lei Maria da Penha (Lei nº 11.340/2006), é expressamente VEDADA a aplicação, nos casos de violência doméstica e familiar contra a mulher, de penas de:"
        ),
        "alternativas": {
            "A": "privação de liberdade em regime fechado.",
            "B": "cesta básica ou outras de prestação pecuniária, bem como a substituição de pena que implique o pagamento isolado de multa.",
            "C": "prestação de serviços à comunidade em qualquer hipótese.",
            "D": "comparecimento obrigatório a programas de recuperação e reeducação.",
            "E": "suspensão condicional da execução da pena.",
        },
        "correta": "B",
        "artigo_literal": "Art. 17 da Lei nº 11.340/2006: 'É vedada a aplicação, nos casos de violência doméstica e familiar contra a mulher, de penas de cesta básica ou outras de prestação pecuniária, bem como a substituição de pena que implique o pagamento isolado de multa.'",
        "pegadinha": "Clássica de lei seca: proibidas cesta básica, prestação pecuniária e pagamento isolado de multa.",
    },
    {
        "id": "le_13",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 13.869/2019 (Abuso de Autoridade) — Art. 13",
        "tema": "Constrangimento a Preso / Exibição à Mídia",
        "enunciado": (
            "Segundo o art. 13 da Lei nº 13.869/2019, constranger o preso ou o detento, mediante violência, grave ameaça ou redução de sua capacidade de resistência, a exibir-se ou ter seu corpo ou parte dele exibido à curiosidade pública, a submeter-se a situação vexatória ou a produzir prova contra si mesmo ou contra terceiro, sujeita o agente à pena de:"
        ),
        "alternativas": {
            "A": "detenção, de 1 a 4 anos, e multa, sem prejuízo da pena cominada à violência.",
            "B": "reclusão, de 2 a 6 anos, apenas.",
            "C": "detenção, de 6 meses a 2 anos, ou multa.",
            "D": "reclusão, de 1 a 3 anos, e perda automática do cargo.",
            "E": "advertência administrativa e multa.",
        },
        "correta": "A",
        "artigo_literal": "Art. 13 da Lei nº 13.869/2019: 'Pena - detenção, de 1 (um) a 4 (quatro) anos, e multa, sem prejuízo da pena cominada à violência.'",
        "pegadinha": "Na Lei de Abuso de Autoridade, TODAS as penas privativas de liberdade são de DETENÇÃO (de 6 meses a 2 anos ou de 1 a 4 anos).",
    },
    {
        "id": "le_14",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 10.826/2003 (Estatuto do Desarmamento) — Art. 12",
        "tema": "Posse Irregular de Arma de Fogo",
        "enunciado": (
            "Nos termos do art. 12 do Estatuto do Desarmamento, possuir ou manter sob sua guarda arma de fogo, acessório ou munição, de uso permitido, em desacordo com determinação legal ou regulamentar, no interior de sua residência ou dependência desta, ou, ainda no seu local de trabalho, desde que seja o titular ou o responsável legal do estabelecimento ou empresa, configura posse irregular, punida com:"
        ),
        "alternativas": {
            "A": "detenção, de 1 a 3 anos, e multa.",
            "B": "reclusão, de 2 a 4 anos, e multa.",
            "C": "reclusão, de 3 a 6 anos, e multa.",
            "D": "detenção, de 6 meses a 1 ano, e multa.",
            "E": "reclusão, de 1 a 3 anos, sem multa.",
        },
        "correta": "A",
        "artigo_literal": "Art. 12 da Lei nº 10.826/2003: 'Pena – detenção, de 1 (um) a 3 (três) anos, e multa.'",
        "pegadinha": "Posse irregular (art. 12) = DETENÇÃO de 1 a 3 anos (só para quem é titular ou responsável legal do local de trabalho, ou na residência).",
    },
    {
        "id": "le_15",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 9.455/1997 (Lei de Tortura) — Art. 1º, § 4º",
        "tema": "Aumento de Pena na Tortura por Agente Público",
        "enunciado": (
            "De acordo com o art. 1º, § 4º, inciso I, da Lei nº 9.455/1997 (Lei de Tortura), se o crime de tortura é cometido por agente público, aumenta-se a pena de:"
        ),
        "alternativas": {
            "A": "um sexto até um terço.",
            "B": "um terço até a metade.",
            "C": "metade até dois terços.",
            "D": "um a dois terços.",
            "E": "o dobro.",
        },
        "correta": "A",
        "artigo_literal": "Art. 1º, § 4º, I, da Lei nº 9.455/1997: 'Aumenta-se a pena de um sexto até um terço: I - se o crime é cometido por agente público;'",
        "pegadinha": "Cuidado: na tortura, o aumento para agente público (ou contra criança/gestante/portador de deficiência/adolescente/maior de 60 anos ou mediante sequestro) é de 1/6 a 1/3.",
    },
    {
        "id": "le_16",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 9.099/1995 (Juizados Especiais) — Art. 61",
        "tema": "Infração de Menor Potencial Ofensivo",
        "enunciado": (
            "Conforme o art. 61 da Lei nº 9.099/1995, consideram-se infrações penais de menor potencial ofensivo, para os efeitos dessa Lei:"
        ),
        "alternativas": {
            "A": "as contravenções penais e os crimes a que a lei comine pena máxima não superior a 2 (dois) anos, cumulada ou não com multa.",
            "B": "apenas as contravenções penais e os crimes com pena máxima inferior a 2 anos.",
            "C": "os crimes punidos com pena mínima não superior a 1 ano.",
            "D": "as contravenções penais e os crimes com pena máxima não superior a 4 anos.",
            "E": "exclusivamente os crimes de ação penal privada com pena máxima até 2 anos.",
        },
        "correta": "A",
        "artigo_literal": "Art. 61 da Lei nº 9.099/1995: 'Consideram-se infrações penais de menor potencial ofensivo, para os efeitos desta Lei, as contravenções penais e os crimes a que a lei comine pena máxima não superior a 2 (dois) anos, cumulada ou não com multa.'",
        "pegadinha": "Não é 'inferior a 2 anos', é 'NÃO SUPERIOR a 2 anos' (inclui pena máxima igual a 2 anos).",
    },
    {
        "id": "le_17",
        "materia": "Legislação Especial",
        "diploma": "Lei nº 8.072/1990 (Crimes Hediondos) — Art. 1º",
        "tema": "Rol Taxativo de Crimes Hediondos",
        "enunciado": (
            "Nos termos do art. 1º da Lei nº 8.072/1990, assinale a alternativa que apresenta crime expressamente considerado HEDIONDO:"
        ),
        "alternativas": {
            "A": "Furto simples praticado durante o repouso noturno.",
            "B": "Extorsão qualificada pela restrição da liberdade da vítima, ocorrência de lesão corporal ou morte.",
            "C": "Homicídio culposo praticado na direção de veículo automotor.",
            "D": "Lesão corporal leve praticada no âmbito doméstico.",
            "E": "Receptação qualificada.",
        },
        "correta": "B",
        "artigo_literal": "Art. 1º, III, da Lei nº 8.072/1990: 'extorsão qualificada pela restrição da liberdade da vítima, ocorrência de lesão corporal ou morte.'",
        "pegadinha": "O Brasil adota o sistema LEGAL (rol taxativo do art. 1º da Lei 8.072/90). Furto qualificado só é hediondo se houver emprego de explosivo ou de artefato análogo que cause perigo comum.",
    },
    {
        "id": "dc_06",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 5º, LVII",
        "tema": "Presunção de Inocência",
        "enunciado": (
            "Nos exatos termos do art. 5º, inciso LVII, da Constituição Federal:"
        ),
        "alternativas": {
            "A": "ninguém será considerado culpado até a prolação de sentença penal condenatória em primeira instância.",
            "B": "ninguém será considerado culpado até o trânsito em julgado de sentença penal condenatória.",
            "C": "ninguém será considerado culpado até a confirmação da condenação em segunda instância.",
            "D": "todo acusado é presumido culpado quando preso em flagrante delito.",
            "E": "ninguém será preso antes do trânsito em julgado, nem mesmo em flagrante delito.",
        },
        "correta": "B",
        "artigo_literal": "Art. 5º, LVII, da CF/88: 'ninguém será considerado culpado até o trânsito em julgado de sentença penal condenatória;'",
        "pegadinha": "A Vunesp troca 'trânsito em julgado' por 'decisão de segunda instância' ou 'recebimento da denúncia'.",
    },
    {
        "id": "dc_07",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 5º, LVIII",
        "tema": "Identificação Criminal",
        "enunciado": (
            "De acordo com o art. 5º, inciso LVIII, da Constituição Federal, o civilmente identificado:"
        ),
        "alternativas": {
            "A": "será obrigatoriamente submetido a identificação criminal em qualquer inquérito policial.",
            "B": "não será submetido a identificação criminal, salvo nas hipóteses previstas em lei.",
            "C": "não poderá, em hipótese alguma, ser submetido a identificação criminal.",
            "D": "só será submetido a identificação criminal em caso de crime hediondo.",
            "E": "deverá ser identificado criminalmente apenas se for estrangeiro.",
        },
        "correta": "B",
        "artigo_literal": "Art. 5º, LVIII, da CF/88: 'o civilmente identificado não será submetido a identificação criminal, salvo nas hipóteses previstas em lei;'",
        "pegadinha": "A regra constitucional admite exceção ('salvo nas hipóteses previstas em lei' — regulamentado pela Lei nº 12.037/2009).",
    },
    {
        "id": "dc_08",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 5º, LXIII",
        "tema": "Direitos do Preso",
        "enunciado": (
            "Segundo o art. 5º, inciso LXIII, da Constituição Federal, o preso será informado de seus direitos, entre os quais o de permanecer calado, sendo-lhe assegurada a assistência:"
        ),
        "alternativas": {
            "A": "exclusivamente de advogado constituído.",
            "B": "da família e de advogado.",
            "C": "apenas de representante do Ministério Público.",
            "D": "de duas testemunhas indicadas pela autoridade policial.",
            "E": "somente após a audiência de custódia.",
        },
        "correta": "B",
        "artigo_literal": "Art. 5º, LXIII, da CF/88: 'o preso será informado de seus direitos, entre os quais o de permanecer calado, sendo-lhe assegurada a assistência da família e de advogado;'",
        "pegadinha": "O texto constitucional garante expressamente a assistência da FAMÍLIA e de ADVOGADO.",
    },
    {
        "id": "dc_09",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 37, caput",
        "tema": "Princípios Expressos da Administração Pública",
        "enunciado": (
            "Conforme o caput do art. 37 da Constituição Federal, a administração pública direta e indireta de qualquer dos Poderes da União, dos Estados, do Distrito Federal e dos Municípios obedecerá aos princípios de:"
        ),
        "alternativas": {
            "A": "legalidade, impessoalidade, moralidade, publicidade e eficiência.",
            "B": "legalidade, finalidade, razoabilidade, proporcionalidade e motivação.",
            "C": "legalidade, impessoalidade, supremacia do interesse público, autotutela e eficiência.",
            "D": "moralidade, publicidade, economicidade, celeridade e indisponibilidade.",
            "E": "legalidade, isonomia, publicidade, segurança jurídica e continuidade.",
        },
        "correta": "A",
        "artigo_literal": "Art. 37, caput, da CF/88: 'legalidade, impessoalidade, moralidade, publicidade e eficiência' (Mnemônico: LIMPE).",
        "pegadinha": "Os princípios da razoabilidade, proporcionalidade, motivação e autotutela são importantes, mas estão implícitos na CF/88 ou expressos na Lei 9.784/99, e não no caput do art. 37.",
    },
    {
        "id": "dc_10",
        "materia": "Direito Constitucional",
        "diploma": "Constituição Federal — Art. 37, XVI",
        "tema": "Acumulação Remunerada de Cargos Públicos",
        "enunciado": (
            "Nos termos do art. 37, inciso XVI, da Constituição Federal, é vedada a acumulação remunerada de cargos públicos, EXCETO quando houver compatibilidade de horários, observado o teto constitucional, para:"
        ),
        "alternativas": {
            "A": "dois cargos de investigador de polícia.",
            "B": "dois cargos de professor; um cargo de professor com outro técnico ou científico; ou dois cargos ou empregos privativos de profissionais de saúde, com profissões regulamentadas.",
            "C": "dois cargos técnicos ou científicos quaisquer.",
            "D": "três cargos de professor, desde que em esferas federativas distintas.",
            "E": "um cargo de delegado de polícia com outro cargo em comissão na iniciativa privada.",
        },
        "correta": "B",
        "artigo_literal": "Art. 37, XVI, da CF/88: a) dois cargos de professor; b) um cargo de professor com outro técnico ou científico; c) dois cargos ou empregos privativos de profissionais de saúde, com profissões regulamentadas.",
        "pegadinha": "Não existe acumulação de dois cargos técnicos, nem de dois cargos policiais.",
    },
    {
        "id": "da_05",
        "materia": "Direito Administrativo",
        "diploma": "Código Tributário Nacional — Art. 78",
        "tema": "Conceito Legal de Poder de Polícia",
        "enunciado": (
            "Nos termos do art. 78 do Código Tributário Nacional, considera-se poder de polícia a atividade da administração pública que, limitando ou disciplinando direito, interesse ou liberdade, regula a prática de ato ou abstenção de fato, em razão de interesse público concernente à segurança, à higiene, à ordem, aos costumes, à disciplina da produção e do mercado, ao exercício de atividades econômicas dependentes de concessão ou autorização do Poder Público, à tranquilidade pública ou ao respeito à propriedade e aos direitos individuais ou coletivos. Essa definição legal traduz:"
        ),
        "alternativas": {
            "A": "o poder disciplinar exclusivo sobre servidores estatutários.",
            "B": "o poder hierárquico entre órgãos da mesma pessoa jurídica.",
            "C": "a polícia administrativa, distinta da polícia judiciária por incidir precipuamente sobre bens, direitos e atividades.",
            "D": "a atividade exclusiva de investigação criminal da Polícia Civil.",
            "E": "o poder regulamentar exercido pelos decretos autônomos.",
        },
        "correta": "C",
        "artigo_literal": "Art. 78 do CTN define a Polícia Administrativa (preventiva, incide sobre bens/direitos/atividades), não se confundindo com a Polícia Judiciária (repressiva/investigativa, incide sobre pessoas, regida pelo CPP).",
        "pegadinha": "A Vunesp ama perguntar a diferença entre Polícia Administrativa (bens/atividades, preventiva) e Polícia Judiciária (pessoas/infrações penais).",
    },
    {
        "id": "da_06",
        "materia": "Direito Administrativo",
        "diploma": "Doutrina e Lei — Atributos do Ato Administrativo",
        "tema": "Atributos do Ato Administrativo (PATI)",
        "enunciado": (
            "O atributo do ato administrativo pelo qual o Poder Público pode exigir de terceiros o cumprimento da obrigação imposta pelo ato, unilateralmente e independentemente da concordância do particular, denomina-se:"
        ),
        "alternativas": {
            "A": "presunção de legitimidade.",
            "B": "tipicidade.",
            "C": "imperatividade.",
            "D": "discricionariedade.",
            "E": "vinculação.",
        },
        "correta": "C",
        "artigo_literal": "PATI: Presunção de legitimidade/veracidade; Autoexecutoriedade (executar diretamente sem ir ao Judiciário); Tipicidade (corresponder a figura definida em lei); Imperatividade (imposição unilateral ao particular).",
        "pegadinha": "Não confunda Imperatividade (impor obrigação unilateralmente) com Autoexecutoriedade (executar materialmente sem ordem judicial).",
    },
    {
        "id": "da_07",
        "materia": "Direito Administrativo",
        "diploma": "Lei nº 12.527/2011 (Lei de Acesso à Informação - LAI) — Art. 11",
        "tema": "Prazo para Fornecimento de Informação na LAI",
        "enunciado": (
            "De acordo com o art. 11, § 1º e § 2º, da Lei nº 12.527/2011 (LAI), não sendo possível conceder o acesso imediato à informação solicitada, o órgão ou entidade deverá atendê-la em prazo não superior a:"
        ),
        "alternativas": {
            "A": "10 dias, prorrogável por mais 5 dias.",
            "B": "15 dias, improrrogáveis.",
            "C": "20 dias, prorrogável por mais 10 dias, mediante justificativa expressa, da qual será cientificado o requerente.",
            "D": "30 dias, prorrogável por mais 30 dias.",
            "E": "5 dias úteis, prorrogáveis por igual período.",
        },
        "correta": "C",
        "artigo_literal": "Art. 11, § 1º e § 2º, da Lei nº 12.527/2011: prazo de 20 dias, prorrogável por mais 10 dias mediante justificativa expressa.",
        "pegadinha": "Regra na LAI: acesso IMEDIATO; se não for possível, até 20 dias (+ 10 dias prorrogáveis).",
    },
    {
        "id": "da_08",
        "materia": "Direito Administrativo",
        "diploma": "Lei nº 8.429/1992 (Improbidade) — Art. 12",
        "tema": "Sanções por Enriquecimento Ilícito (Art. 9º)",
        "enunciado": (
            "Nos termos do art. 12, inciso I, da Lei nº 8.429/1992 (com redação da Lei nº 14.230/2021), na hipótese de ato de improbidade administrativa que importa enriquecimento ilícito (art. 9º), a suspensão dos direitos políticos pode ser aplicada pelo prazo de:"
        ),
        "alternativas": {
            "A": "até 8 anos.",
            "B": "até 10 anos.",
            "C": "até 12 anos.",
            "D": "até 14 anos.",
            "E": "até 5 anos.",
        },
        "correta": "D",
        "artigo_literal": "Art. 12 da Lei nº 8.429/92 (pós-Lei 14.230/21): Art. 9º (Enriquecimento ilícito) = suspensão dos direitos políticos ATÉ 14 ANOS; Art. 10 (Prejuízo ao erário) = ATÉ 12 ANOS; Art. 11 (Princípios) = não há suspensão dos direitos políticos!",
        "pegadinha": "Atualização obrigatória pós-2021: Art. 9º = até 14 anos; Art. 10 = até 12 anos; Art. 11 = sem suspensão de direitos políticos e sem perda da função pública.",
    },
    {
        "id": "da_09",
        "materia": "Direito Administrativo",
        "diploma": "Lei nº 14.133/2021 (Nova Lei de Licitações) — Art. 28",
        "tema": "Modalidades de Licitação",
        "enunciado": (
            "Segundo o art. 28 da Lei nº 14.133/2021 (Nova Lei de Licitações e Contratos Administrativos), são modalidades de licitação:"
        ),
        "alternativas": {
            "A": "pregão, concorrência, concurso, leilão e diálogo competitivo.",
            "B": "pregão, concorrência, tomada de preços, convite e leilão.",
            "C": "concorrência, tomada de preços, concurso e pregão.",
            "D": "convite, leilão, diálogo competitivo e dispensa.",
            "E": "pregão, inexigibilidade, concurso e leilão.",
        },
        "correta": "A",
        "artigo_literal": "Art. 28 da Lei nº 14.133/2021: I - pregão; II - concorrência; III - concurso; IV - leilão; V - diálogo competitivo.",
        "pegadinha": "Tomada de preços e Convite foram EXTINTAS pela Nova Lei de Licitações (Lei 14.133/2021).",
    },
    {
        "id": "dh_04",
        "materia": "Direitos Humanos",
        "diploma": "Declaração Universal dos Direitos Humanos (1948) — Art. V",
        "tema": "Proibição da Tortura na DUDH",
        "enunciado": (
            "Nos exatos termos do Artigo V da Declaração Universal dos Direitos Humanos de 1948:"
        ),
        "alternativas": {
            "A": "ninguém será submetido a tortura, nem a tratamento ou castigo cruel, desumano ou degradante.",
            "B": "admite-se a tortura apenas em situações excepcionais de guerra declarada.",
            "C": "a tortura é vedada apenas contra cidadãos nacionais do Estado signatário.",
            "D": "castigos degradantes são admitidos mediante sentença penal transitada em julgado.",
            "E": "a proibição de tratamento desumano aplica-se somente a presos condenados.",
        },
        "correta": "A",
        "artigo_literal": "Art. V da DUDH: 'Ninguém será submetido a tortura, nem a tratamento ou castigo cruel, desumano ou degradante.'",
        "pegadinha": "Proibição absoluta em tratados de Direitos Humanos: não admite exceções nem em estado de guerra ou emergência pública.",
    },
    {
        "id": "dh_05",
        "materia": "Direitos Humanos",
        "diploma": "Pacto de San José da Costa Rica — Art. 8º, 2",
        "tema": "Garantias Judiciais (Intérprete Gratuito)",
        "enunciado": (
            "De acordo com o Artigo 8º, item 2, alínea 'a', da Convenção Americana sobre Direitos Humanos (Pacto de San José da Costa Rica), toda pessoa acusada de delito tem direito, em plena igualdade, às seguintes garantias mínimas, entre elas o direito do acusado de ser assistido gratuitamente por:"
        ),
        "alternativas": {
            "A": "tradutor ou intérprete, se não compreender ou não falar o idioma do juízo ou tribunal.",
            "B": "perito particular custeado pelo réu.",
            "C": "tradutor apenas se comprovar hipossuficiência econômica.",
            "D": "intérprete somente na fase recursal.",
            "E": "agente consular sem necessidade de tradutor.",
        },
        "correta": "A",
        "artigo_literal": "Art. 8º, 2, 'a', do Pacto de San José: 'direito do acusado de ser assistido gratuitamente por tradutor ou intérprete, se não compreender ou não falar o idioma do juízo ou tribunal;'",
        "pegadinha": "A assistência por tradutor/intérprete é GRATUITA independentemente de comprovação de pobreza, bastando não compreender ou não falar o idioma.",
    },
    {
        "id": "dh_06",
        "materia": "Direitos Humanos",
        "diploma": "Regras de Mandela (ONU) — Regra 11",
        "tema": "Separação de Presos no Sistema Prisional",
        "enunciado": (
            "Conforme as Regras Mínimas das Nações Unidas para o Tratamento de Reclusos (Regras de Mandela), as diferentes categorias de reclusos devem ser mantidas em estabelecimentos prisionais separados ou em diferentes setores do mesmo estabelecimento, devendo os presos provisórios (detidos antes do julgamento) ser mantidos:"
        ),
        "alternativas": {
            "A": "junto com os presos condenados para facilitar o trabalho prisional.",
            "B": "separados dos presos condenados.",
            "C": "em isolamento celular contínuo por 30 dias.",
            "D": "misturados conforme a ordem alfabética de ingresso.",
            "E": "separados apenas se forem reincidentes.",
        },
        "correta": "B",
        "artigo_literal": "Regra 11 das Regras de Mandela: homens e mulheres devem ficar separados; presos provisórios devem ser mantidos separados dos presos condenados; jovens presos separados dos adultos.",
        "pegadinha": "Princípio básico das Regras de Mandela e da LEP brasileira (art. 84): preso provisório NÃO fica junto com condenado.",
    },
    {
        "id": "lp_07",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Uso dos Porquês",
        "tema": "Emprego de Por que / Porque / Por quê / Porquê",
        "enunciado": (
            "Assinale a alternativa em que o uso do 'porquê' está CORRETO segundo a norma-padrão:"
        ),
        "alternativas": {
            "A": "Não entendemos porque o suspeito fugiu pela janela.",
            "B": "O delegado perguntou o por que daquela diligência urgente.",
            "C": "Gostaria de saber por que o relatório não foi entregue ontem.",
            "D": "O inquérito foi devolvido, por quê faltavam assinaturas.",
            "E": "Você não compareceu à oitiva por que?",
        },
        "correta": "C",
        "artigo_literal": "'Por que' (separado e sem acento) usa-se em perguntas diretas ou indiretas ('por qual razão/motivo').",
        "pegadinha": "Em (B), antecedido de artigo ('o'), usa-se 'porquê' (junto e com acento); em (E), no final da frase, usa-se 'por quê' (separado e com acento).",
    },
    {
        "id": "lp_08",
        "materia": "Língua Portuguesa",
        "diploma": "Gramática Vunesp — Pronomes Relativos",
        "tema": "Emprego de 'Cujo' e 'Onde'",
        "enunciado": (
            "Assinale a alternativa em que o emprego do pronome relativo está CORRETO segundo a norma-padrão:"
        ),
        "alternativas": {
            "A": "O caso onde o investigador trabalhou foi solucionado.",
            "B": "O policial cuja a viatura apresentou defeito solicitou apoio.",
            "C": "A testemunha cujo depoimento foi decisivo compareceu ao fórum.",
            "D": "O crime cujo o autor fugiu ocorreu na zona sul.",
            "E": "A reunião onde todos concordaram durou duas horas.",
        },
        "correta": "C",
        "artigo_literal": "'Cujo' indica posse entre dois substantivos e NUNCA admite artigo depois dele ('cujo depoimento', jamais 'cujo o' ou 'cuja a').",
        "pegadinha": "'Onde' só deve ser usado para LUGAR físico (em (A) e (E) o correto seria 'em que' / 'no qual' / 'na qual').",
    },
    {
        "id": "inf_07",
        "materia": "Informática",
        "diploma": "Microsoft Excel — Referência Absoluta e CONT.SE",
        "tema": "Referência Absoluta ($) e Função CONT.SE",
        "enunciado": (
            "No Microsoft Excel, ao digitar a referência =$A$1+B1 na célula C1 e arrastar a alça de preenchimento para a célula C2, a fórmula resultante em C2 será:"
        ),
        "alternativas": {
            "A": "=$A$2+B2",
            "B": "=$A$1+B2",
            "C": "=A1+B1",
            "D": "=$A$1+B1",
            "E": "=$B$1+C2",
        },
        "correta": "B",
        "artigo_literal": "O cifrão ($) trava a coluna e/ou a linha na cópia de fórmulas: $A$1 permanece fixo (referência absoluta), enquanto B1 (relativa) avança uma linha para B2.",
        "pegadinha": "Questão clássica da Vunesp sobre Excel: o que tem $ não muda ao arrastar!",
    },
    {
        "id": "inf_08",
        "materia": "Informática",
        "diploma": "Segurança da Informação — Backup",
        "tema": "Backup Completo, Incremental e Diferencial",
        "enunciado": (
            "Sobre os tipos de cópia de segurança (backup), o tipo de backup que copia apenas os arquivos criados ou modificados desde o último backup (seja ele completo ou incremental) e marca/limpa o atributo de arquivamento é o:"
        ),
        "alternativas": {
            "A": "Backup Completo (Normal).",
            "B": "Backup Incremental.",
            "C": "Backup Diferencial.",
            "D": "Backup Espelhado.",
            "E": "Restore Ponto-a-Ponto.",
        },
        "correta": "B",
        "artigo_literal": "Incremental: copia apenas o que mudou desde o último backup (completo ou incremental) e LIMPA o atributo de arquivamento (mais rápido para gravar). Diferencial: copia tudo desde o último COMPLETO e NÃO limpa o atributo.",
        "pegadinha": "Diferencial = sempre em relação ao último COMPLETO; Incremental = em relação ao último backup qualquer.",
    },
    {
        "id": "rlm_07",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica Proposicional — Tabela-Verdade",
        "tema": "Disjunção Exclusiva (Ou... ou...)",
        "enunciado": (
            "Considere a proposição composta: 'Ou Ana foi aprovada para Investigador, ou Ana foi aprovada para Escrivão'. Sabendo-se que essa proposição composta é VERDADEIRA, conclui-se necessariamente que:"
        ),
        "alternativas": {
            "A": "Ana pode ter sido aprovada nos dois cargos ao mesmo tempo.",
            "B": "exatamente uma das afirmações simples é verdadeira e a outra é falsa.",
            "C": "ambas as afirmações simples são verdadeiras.",
            "D": "ambas as afirmações simples são falsas.",
            "E": "Ana não foi aprovada em nenhum dos dois cargos.",
        },
        "correta": "B",
        "artigo_literal": "Na disjunção exclusiva (Ou P, ou Q), a proposição composta só é verdadeira quando os valores lógicos de P e Q são DIFERENTES (uma V e a outra F).",
        "pegadinha": "Não confunda 'P ou Q' (inclusivo: V se pelo menos uma for V) com 'Ou P, ou Q' (exclusivo: V somente se exatamente uma for V).",
    },
    {
        "id": "rlm_08",
        "materia": "Raciocínio Lógico (RLM)",
        "diploma": "Lógica de Argumentação — Diagramas Lógicos",
        "tema": "Silogismo com 'Todo' e 'Algum'",
        "enunciado": (
            "Considere verdadeiras as premissas: 'Todo escrivão é servidor público' e 'Algum estudante de Direito é escrivão'. A partir dessas informações, conclui-se necessariamente que:"
        ),
        "alternativas": {
            "A": "Todo servidor público é estudante de Direito.",
            "B": "Nenhum estudante de Direito é servidor público.",
            "C": "Algum estudante de Direito é servidor público.",
            "D": "Todo estudante de Direito é escrivão.",
            "E": "Todo servidor público é escrivão.",
        },
        "correta": "C",
        "artigo_literal": "Se existe ao menos um estudante de Direito que é escrivão, e TODO escrivão está dentro do conjunto dos servidores públicos, então esse estudante também é servidor público.",
        "pegadinha": "Na Vunesp, nunca inverta 'Todo A é B' para 'Todo B é A'!",
    },
)


def listar_materias_com_questoes() -> list[str]:
    """Retorna as matérias disponíveis no banco de questões na ordem do edital."""
    presentes = {q["materia"] for q in QUESTOES_LEI_SECA}
    ordem = [
        "Língua Portuguesa",
        "Direito Penal",
        "Direito Processual Penal",
        "Legislação Especial",
        "Direito Constitucional",
        "Direito Administrativo",
        "Direitos Humanos",
        "Informática",
        "Raciocínio Lógico (RLM)",
    ]
    return [m for m in ordem if m in presentes]


def gerar_simulado(
    materia: str = "Todas (Simulado Misto Vunesp)",
    quantidade: int = 10,
    seed: int | None = None,
) -> list[dict[str, Any]]:
    """Seleciona e embaralha questões de lei seca conforme o filtro escolhido."""
    if materia == "Todas (Simulado Misto Vunesp)":
        pool = list(QUESTOES_LEI_SECA)
    else:
        pool = [q for q in QUESTOES_LEI_SECA if q["materia"] == materia]

    rng = random.Random(seed)
    rng.shuffle(pool)
    return pool[: max(1, min(quantidade, len(pool)))]
