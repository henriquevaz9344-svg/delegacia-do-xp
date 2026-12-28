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
)


def listar_materias_com_questoes() -> list[str]:
    """Retorna as matérias disponíveis no banco de questões na ordem do edital."""
    presentes = {q["materia"] for q in QUESTOES_LEI_SECA}
    ordem = [
        "Direito Penal",
        "Direito Processual Penal",
        "Legislação Especial",
        "Direito Constitucional",
        "Direito Administrativo",
        "Direitos Humanos",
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
