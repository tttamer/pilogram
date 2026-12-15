#!/usr/bin/env python3
"""
Create all 17 RIPEAM-72 / IMO COLREG 2018 study posts (018-034)
referencing the 3D isometric PNGs in ./content/posts/media/.
"""
import json
from pathlib import Path

POSTS_DIR = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/posts")
STATE_PATH = Path("/Users/ttamer/Documents/PSCPP/pscpp-gram/public/content/state.json")

POSTS = [
    {
        "id": "2026-12-15-sec7-colregs-018-part-a",
        "created_at": "2026-12-15T22:00:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte A – Generalidades • Regras 1, 2 e 3",
            "pages": "Regras 1–3",
            "anchor_concept": "Aplicação, Responsabilidade (Perigo Imediato) e Definições Gerais"
        },
        "format": "flashcard_carousel",
        "slides": [
            {
                "type": "question",
                "title": "Slide 1/3 • Parte A (Regras 1, 2 e 3)",
                "prompt": "Segundo o RIPEAM-72: (1) Quando é permitido/exigido desviar-se das Regras (Regra 2-b)? (2) Qual a definição literal de 'em movimento' (underway) e por que a pesca de corrico NÃO caracteriza embarcação engajada na pesca?",
                "media_url": "./content/posts/media/colregs-3d-018-part-a-rules1-3.png"
            },
            {
                "type": "concept",
                "title": "Slide 2/3 • Regra 2 (Responsabilidade) — Texto Literal",
                "body": "TRECHO LITERAL • RIPEAM-72 Regra 2:\n\"(a) Nada nessas Regras dispensará qualquer embarcação, ou seu proprietário, seu Comandante ou sua tripulação, das consequências de qualquer negligência no cumprimento destas Regras ou de qualquer precaução que possa ser exigida pela prática normal de marinheiro ou pelas circunstâncias especiais do caso.\n(b) Ao interpretar e cumprir estas Regras, deverão ser levados na devida conta todos os perigos da navegação e de abalroamento e quaisquer circunstâncias especiais, inclusive as limitações das embarcações envolvidas, que possam tornar um desvio das presentes Regras necessário para evitar perigo imediato.\"",
                "media_url": "./content/posts/media/colregs-3d-018-part-a-rules1-3.png"
            },
            {
                "type": "answer",
                "title": "Slide 3/3 • Regra 3 (Definições-Chave)",
                "body": "• Em movimento (Regra 3-i): não se acha fundeada, nem amarrada a terra, nem encalhada.\n• Engajada na pesca (Regra 3-d): pescando com redes, linhas, redes de arrasto ou outros apetrechos que restrinjam sua manobrabilidade, mas NÃO inclui pesca com linha de corrico (trolling lines).\n• À vista uma da outra (Regra 3-k): apenas quando uma pode ser observada visualmente pela outra.\n• Comprimento e Boca (Regra 3-j): comprimento total (LOA) e maior boca.",
                "exam_tip": "PEGADINHA CLÁSSICA: Embarcação 'em movimento' (underway) NÃO significa necessariamente 'com seguimento' (making way). Um navio à deriva com máquinas paradas está EM MOVIMENTO, porém SEM SEGUIMENTO!"
            }
        ],
        "caption": "Parte A completa do RIPEAM/COLREG (Regras 1, 2 e 3) com diagrama 3D isométrico e definições literais. #RIPEAM #COLREG #ParteA #Regra2 #Regra3 #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "ParteA", "Regra2", "Regra3"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-019-lookout-speed",
        "created_at": "2026-12-15T22:01:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte B • Seção I – Regras 4, 5 e 6",
            "pages": "Regras 4–6",
            "anchor_concept": "Vigia Permanente e os 6+6 Fatores da Velocidade Segura"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 4, 5 e 6 • Vigia & Velocidade Segura",
                "prompt": "Quais meios devem ser empregados na vigilância permanente (Regra 5) e quais são os 6 fatores gerais + 6 fatores adicionais de radar que determinam a Velocidade Segura (Regra 6)?",
                "media_url": "./content/posts/media/colregs-3d-019-rules4-6-lookout-speed.png"
            },
            {
                "type": "answer",
                "title": "Visual + Auditiva + Todos os Meios • 6 Fatores + 6 Radar",
                "body": "TRECHO LITERAL • RIPEAM-72 Regra 5 (Vigia):\n\"Cada embarcação deve manter, permanentemente, uma vigilância apropriada, visual e auditiva, bem como através de todos os meios disponíveis apropriados às circunstâncias e condições existentes, a fim de avaliar plenamente a situação e o risco de abalroamento.\"\n\nREGRA 6 (Velocidade Segura):\n• 6(a) Todas as embarcações: (i) visibilidade; (ii) densidade de tráfego (inclusive concentrações de pesqueiros); (iii) manobrabilidade (distância de parada e curva de giro); (iv) à noite, luzes de fundo (terra/reflexão das próprias luzes); (v) vento, mar, corrente e proximidade de perigos; (vi) calado x profundidade disponível.\n• 6(b) Adicionais com radar em uso: (i) características/limitações do radar; (ii) restrições da escala de distância; (iii) efeito do mar/clima/interferências; (iv) pequenas embarcações/gelo não detectados; (v) número/posição/movimento de alvos; (vi) avaliação mais exata da visibilidade.",
                "exam_tip": "O radar/AIS/ECDIS JAMAIS substitui a vigilância visual e auditiva exigida pela Regra 5. Além disso, as luzes de fundo em terra (backscatter) são fator expresso da Regra 6(a)(iv)!"
            }
        ],
        "caption": "Regras 4, 5 e 6 do RIPEAM: Vigia permanente e os 12 fatores da Velocidade Segura em diagrama 3D. #RIPEAM #COLREG #Regra5 #Regra6 #VelocidadeSegura #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra5", "Regra6", "Vigia", "VelocidadeSegura"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-020-risk-action",
        "created_at": "2026-12-15T22:02:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte B • Seção I – Regras 7 e 8",
            "pages": "Regras 7–8",
            "anchor_concept": "Risco de Abalroamento e Manobra Evasiva Positiva e Ampla"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 7 e 8 • Risco de Abalroamento & Manobra",
                "prompt": "Quando o risco de abalroamento deve ser considerado existente (Regra 7) e quais são as características obrigatórias da manobra para evitá-lo (Regra 8)?",
                "media_url": "./content/posts/media/colregs-3d-020-rules7-8-risk-action.png"
            },
            {
                "type": "answer",
                "title": "Marcação Constante (e Dúvida!) • Manobra Positiva, Ampla e Antecipada",
                "body": "REGRA 7 (Risco de Abalroamento):\n• 7(a): Em caso de DÚVIDA, considerar que o risco EXISTE.\n• 7(c): NÃO fazer suposições com base em informações escassas, especialmente informações radar.\n• 7(d)(i): Considerar risco existente se a marcação na agulha (bússola) de embarcação que se aproxima NÃO variar apreciavelmente.\n• 7(d)(ii): Mesmo com variação apreciável, pode haver risco ao aproximar-se de navio muito grande, reboque ou a curta distância.\n\nREGRA 8 (Manobra para Evitar Abalroamento):\n• 8(a): Positiva, com ampla antecedência e conforme boa prática marinha.\n• 8(b): Alteração de rumo/velocidade suficientemente grande para ser prontamente percebida (evitar sucessão de pequenas alterações!).\n• 8(c): Só alteração de rumo pode ser a mais eficaz se houver espaço livre suficiente.\n• 8(e): Se necessário para evitar colisão ou ganhar tempo, reduzir velocidade, parar máquinas ou dar atrás.",
                "exam_tip": "Regra 8(f): Uma embarcação obrigada a 'não impedir' a passagem de outra continua obrigada a tomar ação antecipada e, se houver risco de abalroamento, cumprir integralmente todas as Regras da Parte B!"
            }
        ],
        "caption": "Regras 7 e 8 do RIPEAM/COLREG: Marcação constante, proibição de suposições radar escassas e manobra ampla. #RIPEAM #COLREG #Regra7 #Regra8 #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra7", "Regra8", "RiscoDeAbalroamento"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-021-narrow-channels",
        "created_at": "2026-12-15T22:03:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte B • Seção I – Regra 9 & Regra 34(c),(e)",
            "pages": "Regra 9",
            "anchor_concept": "Navegação em Canais Estreitos e Vias de Acesso"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regra 9 • Canais Estreitos (Narrow Channels)",
                "prompt": "Em um canal estreito: (1) Qual lado do canal deve ser mantido? (2) Quem NÃO pode impedir o trânsito nem cruzar? (3) Quais os sinais de ultrapassagem (9-e) e curva cega (9-f)?",
                "media_url": "./content/posts/media/colregs-3d-021-rule9-narrow-channels.png"
            },
            {
                "type": "answer",
                "title": "Borda de Boreste • Não Impedir (<20m/Vela/Pesca) • Sinais da R.34",
                "body": "TRECHO LITERAL • RIPEAM-72 Regra 9:\n• 9(a): Manter-se tão próximo quanto possível do limite exterior do canal que esteja a seu BORESTE (BE), sempre que seguro e praticável.\n• 9(b): Embarcação < 20 m ou à VELA não deve impedir a passagem de embarcação que só possa navegar com segurança dentro do canal.\n• 9(c): Embarcação engajada na PESCA não deve impedir a passagem de qualquer outra embarcação navegando dentro do canal.\n• 9(d): NÃO CRUZAR o canal se impedir passagem de embarcação restrita ao canal (na dúvida, esta pode soar 5+ apitos curtos • • • • •).\n• 9(e) + 34(c): Ultrapassagem que exija manobra do alcançado: (– – •) por BE; (– – • •) por BB; alcançado concorda com (– • – •).\n• 9(f) + 34(e): Curva com obstáculo visual: 1 apito longo (–); resposta do outro lado: 1 apito longo (–).\n• 9(g): Evitar fundear em canal estreito.",
                "exam_tip": "A Regra 9(e)(ii) determina expressamente que a troca de sinais NÃO isenta a embarcação alcançadora de suas obrigações segundo a Regra 13!"
            }
        ],
        "caption": "Regra 9 completa do RIPEAM em 3D: borda de Boreste, proibição de impedir/cruzar e apitos em canal estreito. #RIPEAM #COLREG #Regra9 #CanaisEstreitos #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra9", "CanaisEstreitos"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-022-tss",
        "created_at": "2026-12-15T22:04:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte B • Seção I – Regra 10",
            "pages": "Regra 10",
            "anchor_concept": "Esquemas de Separação de Tráfego (TSS)"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regra 10 • Esquemas de Separação de Tráfego (TSS)",
                "prompt": "Em um TSS adotado pela IMO: (1) Como se deve cruzar uma faixa de tráfego (atenção: aproamento vs rumo)? (2) Como entrar/sair lateralmente? (3) Quem pode usar a Zona de Tráfego Costeiro?",
                "media_url": "./content/posts/media/colregs-3d-022-rule10-tss.png"
            },
            {
                "type": "answer",
                "title": "Aproamento Perpendicular (90°) • Menor Ângulo • Zona Costeira",
                "body": "TRECHO LITERAL • IMO COLREG 2018 Rule 10:\n• 10(a): Não isenta nenhuma embarcação de sua obrigação sob qualquer outra Regra.\n• 10(b): Seguir na faixa no sentido geral; manter-se safo da linha/zona de separação; entrar/sair pelas extremidades ou lateralmente com o MENOR ÂNGULO possível.\n• 10(c): Evitar cruzar faixas de tráfego; se obrigada a cruzar, fazê-lo com o APROAMENTO (heading) o mais próximo possível da PERPENDICULAR (90°) à direção geral do fluxo.\n• 10(d): Zona de Tráfego Costeiro: só para quem não pode usar a faixa com segurança, ou embarcações < 20 m, à vela, pesca, ou demandando/saindo de porto, instalação offshore ou estação de praticagem.\n• 10(i)/(j): Pesca não impede nenhuma embarcação; < 20 m e vela não impedem navio a motor.\n• 10(k)/(l): Isenção para RAM em manutenção de auxílios à navegação ou cabos submarinos.",
                "exam_tip": "PEGADINHA CLÁSSICA: O cruzamento da Regra 10(c) é com o APROAMENTO (proa / heading) perpendicular ao fluxo, e NÃO o rumo no fundo (COG) — mesmo que haja corrente transversal!"
            }
        ],
        "caption": "Regra 10 (TSS) do RIPEAM/COLREG em 3D: cruzamento com aproamento a 90°, zona costeira e isenções de RAM. #RIPEAM #COLREG #Regra10 #TSS #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra10", "TSS"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-023-sailing",
        "created_at": "2026-12-15T22:05:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte B • Seção II – Regras 11 e 12",
            "pages": "Regras 11–12",
            "anchor_concept": "Embarcações à Vela (Amura a BB, Barlavento e Dúvida)"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 11 e 12 • Embarcações à Vela",
                "prompt": "Quando duas embarcações à vela se aproximam com risco de abalroamento: (1) Vento em bordos diferentes; (2) Vento pelo mesmo bordo; (3) Em caso de dúvida. Como se define o bordo de barlavento?",
                "media_url": "./content/posts/media/colregs-3d-023-rules11-12-sailing.png"
            },
            {
                "type": "answer",
                "title": "Amura a BB Manobra • Barlavento Manobra • Oposto à Vela Grande",
                "body": "TRECHO LITERAL • RIPEAM-72 Regra 12:\n• 12(a)(i): Quando cada uma tiver o vento de um bordo diferente, a que recebe o vento por BOMBORDO deverá manter-se fora do caminho da outra.\n• 12(a)(ii): Quando ambas tiverem o vento do mesmo bordo, a que estiver a BARLAVENTO deverá manter-se fora do caminho da que estiver a SOTAVENTO.\n• 12(a)(iii): Se uma embarcação que recebe vento por bombordo avista outra a barlavento e NÃO pode determinar com certeza o bordo do vento desta, deverá manter-se fora do caminho da outra.\n• 12(b): Bordo de BARLAVENTO é o bordo OPOSTO àquele em que estiver caçada a vela grande (ou, em pano redondo, a maior vela latina).",
                "exam_tip": "Cuidado: se o veleiro estiver usando motor (propulsão mecânica) além das velas, ele é considerado embarcação de PROPULSÃO MECÂNICA (Regra 3-b/c) — perde a prioridade da Regra 18!"
            }
        ],
        "caption": "Regras 11 e 12 do RIPEAM: os 3 casos entre embarcações à vela e a definição de barlavento. #RIPEAM #COLREG #Regra12 #Vela #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra11", "Regra12", "Vela"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-024-restricted-vis",
        "created_at": "2026-12-15T22:06:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte B • Seção III – Regra 19",
            "pages": "Regra 19",
            "anchor_concept": "Condução em Visibilidade Restrita (Radar e Apito a Vante)"
        },
        "format": "flashcard_carousel",
        "slides": [
            {
                "type": "question",
                "title": "Slide 1/3 • Regra 19 (Visibilidade Restrita)",
                "prompt": "Quando NÃO estão à vista uma da outra: (1) Há embarcação preferencial? (2) Ao detectar só pelo radar, quais guinadas devem ser evitadas (a vante vs no través/a ré)? (3) O que fazer ao ouvir apito de nevoeiro a vante do través?",
                "media_url": "./content/posts/media/colregs-3d-024-rule19-restricted-vis.png"
            },
            {
                "type": "concept",
                "title": "Slide 2/3 • Regra 19(b) & 19(d) — Detecção pelo Radar",
                "body": "TRECHO LITERAL • IMO COLREG 2018 Rule 19(d):\n\"A vessel which detects by radar alone the presence of another vessel shall determine if a close-quarters situation is developing and/or risk of collision exists. If so, she shall take avoiding action in ample time, provided that when such action consists of an alteration of course, so far as possible the following shall be avoided:\n(i) an alteration of course to port for a vessel forward of the beam, other than for a vessel being overtaken;\n(ii) an alteration of course towards a vessel abeam or abaft the beam.\"",
                "media_url": "./content/posts/media/colregs-3d-024-rule19-restricted-vis.png"
            },
            {
                "type": "trap",
                "title": "Slide 3/3 • Regra 19(e) — Ouvir Apito a Vante do Través",
                "body": "• Regra 19(b): Velocidade segura + propulsão mecânica com MÁQUINAS PRONTAS para manobra imediata.\n• Regra 19(e): Salvo se determinado que NÃO existe risco de abalroamento, toda embarcação que ouvir aparentemente a VANTE do seu través o sinal de nevoeiro de outra (ou não puder evitar grande proximidade) deve REDUZIR A VELOCIDADE ao mínimo necessário para manter o rumo (steerageway) e, se necessário, TIRAR TODO O SEGUIMENTO.",
                "exam_tip": "PEGADINHA NÚMERO 1 DA REGRA 19: Na Seção III (não à vista), NÃO há navio preferencial nem obrigado — a Regra 18 e a Regra 15 NÃO se aplicam enquanto não houver contato visual!"
            }
        ],
        "caption": "Regra 19 do RIPEAM/COLREG completa em 3D: detecção radar, máquinas prontas e redução ao mínimo de governo. #RIPEAM #COLREG #Regra19 #VisibilidadeRestrita #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra19", "VisibilidadeRestrita", "Radar"],
        "difficulty": 3
    },
    {
        "id": "2026-12-15-sec7-colregs-025-light-sectors",
        "created_at": "2026-12-15T22:07:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regras 20 e 21",
            "pages": "Regras 20–21",
            "anchor_concept": "Definições e Arcos Horizontais de Luzes (225°, 112,5°, 135°, 360°)"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 20 e 21 • Setores e Arcos de Luzes",
                "prompt": "Qual o período de exibição das luzes e marcas (Regra 20) e quais são as cores e os arcos exatos em graus das luzes de Mastro, Bordos (BE/BB), Alcançado, Reboque, Circular e Lampejante (Regra 21)?",
                "media_url": "./content/posts/media/colregs-3d-025-rules20-21-light-sectors.png"
            },
            {
                "type": "answer",
                "title": "225° Mastro • 112,5° BE Verde / BB Vermelha • 135° Popa",
                "body": "• Regra 20: Luzes do pôr ao nascer do sol (e em visibilidade restrita); Marcas durante o dia.\n• 21(a) Luz de Mastro: BRANCA, sobre o eixo longitudinal, arco de 225° (da proa até 22,5° a ré do través de cada bordo).\n• 21(b) Luzes de Bordo: VERDE a Boreste (BE) e VERMELHA a Bombordo (BB), 112,5° cada (combinada no eixo se L < 20 m).\n• 21(c) Luz de Alcançado: BRANCA na popa, arco de 135° (67,5° de direito a ré para cada bordo).\n• 21(d) Luz de Reboque: AMARELA, arco de 135° idêntico ao do alcançado.\n• 21(e) Luz Circular: 360° ininterrupto no horizonte.\n• 21(f) Luz Lampejante: lampejos regulares à frequência ≥ 120 por minuto.",
                "exam_tip": "Observe a soma geométrica: 225° (Mastro) + 135° (Alcançado) = 360°! E 22,5° equivale exatamente a 2 quartas (1 quarta = 11,25°)."
            }
        ],
        "caption": "Regras 20 e 21 do RIPEAM em 3D: todos os arcos de visibilidade (225°, 112,5°, 135°, 360°) com BE Verde e BB Vermelho. #RIPEAM #COLREG #Regra21 #LuzesDeNavegacao #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra20", "Regra21", "SetoresDeLuzes"],
        "difficulty": 1
    },
    {
        "id": "2026-12-15-sec7-colregs-026-visibility-ranges",
        "created_at": "2026-12-15T22:08:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regra 22",
            "pages": "Regra 22",
            "anchor_concept": "Alcances Luminosos Mínimos em Milhas Náuticas por Porte"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regra 22 • Visibilidade das Luzes (Alcances em MN)",
                "prompt": "Qual o alcance mínimo em milhas náuticas das luzes de Mastro, Bordos, Alcançado, Reboque e Circular para embarcações: (a) ≥ 50 m; (b) 12 m ≤ L < 50 m (atenção ao corte de 20 m!); (c) < 12 m; (d) objetos submersos?",
                "media_url": "./content/posts/media/colregs-3d-026-rule22-visibility-ranges.png"
            },
            {
                "type": "answer",
                "title": "Mastro: 6 / 5 (ou 3) / 2 MN • Bordos: 3 / 2 / 1 MN",
                "body": "TABELA LITERAL • RIPEAM-72 Regra 22:\n• (a) L ≥ 50 m: Mastro = 6 MN | Bordo, Alcançado, Reboque e Circular = 3 MN.\n• (b) 12 m ≤ L < 50 m: Mastro = 5 MN (EXCETO se L < 20 m -> 3 MN!) | Bordo, Alcançado, Reboque e Circular = 2 MN.\n• (c) L < 12 m: Mastro = 2 MN | Bordo = 1 MN | Alcançado = 2 MN | Reboque = 2 MN | Circular = 2 MN.\n• (d) Embarcações/objetos inconspícuos, parcialmente submersos rebocados: Luz circular branca = 3 MN.",
                "exam_tip": "DUAS PEGADINHAS CLÁSSICAS: (1) Entre 12 m e 20 m, a luz de mastro tem alcance de 3 MN (não 5 MN!). (2) Abaixo de 12 m, somente as luzes de bordo caem para 1 MN — alcançado, reboque e circular continuam 2 MN!"
            }
        ],
        "caption": "Regra 22 do RIPEAM decorada em 3D: tabela exata de milhas náuticas para L ≥ 50m, 12–50m, < 12m e objetos submersos. #RIPEAM #COLREG #Regra22 #MilhasNauticas #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra22", "AlcanceDeLuzes"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-027-power-driven",
        "created_at": "2026-12-15T22:09:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regra 23",
            "pages": "Regra 23",
            "anchor_concept": "Embarcações de Propulsão Mecânica em Movimento (ACV, WIG, <12m, <7m)"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regra 23 • Propulsão Mecânica em Movimento",
                "prompt": "Quais luzes exibe uma embarcação de propulsão mecânica: (1) ≥ 50 m vs < 50 m; (2) Hovercraft (ACV) sem deslocamento; (3) WIG craft em decolagem/pouso; (4) L < 12 m e L < 7 m (≤ 7 nós)?",
                "media_url": "./content/posts/media/colregs-3d-027-rule23-power-driven.png"
            },
            {
                "type": "answer",
                "title": "1 ou 2 Mastros • ACV (Amarela Lamp.) • WIG (Vermelha Lamp.)",
                "body": "• 23(a): Luz de mastro a vante + 2ª luz de mastro a ré e mais alta (OBRIGATÓRIA se L ≥ 50 m; opcional se L < 50 m) + bordos + alcançado.\n• 23(b) Colchão de Ar (ACV) em modo sem deslocamento: além de 23(a), 1 luz circular AMARELA LAMPEJANTE.\n• 23(c) Embarcação WIG (decolando, pousando ou voando junto à superfície): além de 23(a), 1 luz circular VERMELHA LAMPEJANTE de alta intensidade.\n• 23(d)(i) L < 12 m: pode exibir 1 luz circular branca + luzes de bordo.\n• 23(d)(ii) L < 7 m e velocidade máxima ≤ 7 nós: pode exibir apenas 1 luz circular branca (e, se praticável, bordos).",
                "exam_tip": "Diferencie: ACV (hovercraft) = luz AMARELA lampejante; WIG = luz VERMELHA lampejante de alta intensidade. E navio a motor parado em movimento (sem seguimento) NÃO apaga bordos nem mastro!"
            }
        ],
        "caption": "Regra 23 do RIPEAM em 3D: todos os portes de propulsão mecânica, hovercraft (ACV) e WIG craft. #RIPEAM #COLREG #Regra23 #PropulsaoMecanica #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra23", "ACV", "WIG"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-028-towing-pushing",
        "created_at": "2026-12-15T22:10:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regra 24",
            "pages": "Regra 24",
            "anchor_concept": "Reboque e Empurra (>200m, Composta Rígida, Objetos Submersos)"
        },
        "format": "flashcard_carousel",
        "slides": [
            {
                "type": "question",
                "title": "Slide 1/3 • Regra 24 (Reboque e Empurra)",
                "prompt": "Como se mede o comprimento do reboque na Regra 24(a) e o que muda quando passa de 200 m? Qual a diferença entre empurra em unidade composta rígida (24-b) vs não rígida / a contrabordo (24-c)?",
                "media_url": "./content/posts/media/colregs-3d-028-rule24-towing-pushing.png"
            },
            {
                "type": "concept",
                "title": "Slide 2/3 • Reboque pela Popa (24-a) & Empurra (24-b/c)",
                "body": "• Medição (24-a): da POPA do rebocador até a EXTREMIDADE A RÉ do rebocado.\n• ≤ 200 m: 2 luzes de mastro em linha vertical.\n• > 200 m: 3 luzes de mastro em linha vertical + 1 LOSANGO preto de dia (no rebocador E no rebocado!).\n• Popa do rebocador: luz AMARELA de reboque (135°) verticalmente ACIMA da luz branca de alcançado.\n• 24(b) Unidade composta rígida: exibe luzes normais de propulsão mecânica (Regra 23).\n• 24(c) Empurra a vante não-rígida ou reboque a contrabordo: 2 luzes de mastro + bordos + alcançado (SEM luz amarela de reboque!).",
                "media_url": "./content/posts/media/colregs-3d-028-rule24-towing-pushing.png"
            },
            {
                "type": "trap",
                "title": "Slide 3/3 • Objeto Inconspícuo Parcialmente Submerso (24-g)",
                "body": "• Boca < 25 m: 1 luz circular branca (3 MN) a vante e 1 a ré (se L ≤ 25 m, basta 1 a ré).\n• Boca ≥ 25 m: + 2 luzes circulares brancas nas extremidades da boca.\n• Comprimento > 100 m: + luzes circulares brancas intermediárias (espaçamento ≤ 100 m).\n• Dia: 1 LOSANGO a ré (e se reboque > 200 m, mais 1 LOSANGO a vante!).",
                "exam_tip": "ATENÇÃO: Na empurra ou reboque a contrabordo (24-c), o rebocador exibe 2 luzes de mastro, mas NÃO exibe a luz amarela de reboque na popa! Luz amarela de reboque é exclusiva do reboque pela popa (24-a)."
            }
        ],
        "caption": "Regra 24 do RIPEAM em 3D: reboque > 200m (3 mastros + losango), empurra rígida vs não-rígida e objetos submersos. #RIPEAM #COLREG #Regra24 #Reboque #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra24", "Reboque", "Empurra"],
        "difficulty": 3
    },
    {
        "id": "2026-12-15-sec7-colregs-029-sailing-fishing",
        "created_at": "2026-12-15T22:11:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regras 25 e 26 & Anexo II",
            "pages": "Regras 25–26",
            "anchor_concept": "Vela, Remos, Pesca de Arrasto e Outras Pescas"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 25 e 26 • Embarcações à Vela, Remos e Pesca",
                "prompt": "Qual a diferença luminosa e de marcas diurnas entre: (1) Veleiro (<20m vs ≥20m vs motor+vela); (2) Pesca de Arrasto (Trawling); (3) Outras Pescas (inclusive apetrecho > 150 m)?",
                "media_url": "./content/posts/media/colregs-3d-029-rules25-26-sailing-fishing.png"
            },
            {
                "type": "answer",
                "title": "Red/Green (Vela) • Green/White (Arrasto) • Red/White (Outras)",
                "body": "• REGRA 25 (Vela): Bordos + Alcançado (se L < 20m, pode usar lanterna TRICOLOR no tope). Opcional no tope (sem tricolor): VERMELHA sobre VERDE.\n• 25(e) Vela + Motor: de dia exibe 1 CONE VÉRTICE PARA BAIXO (de noite, luzes de propulsão mecânica!).\n• REGRA 26(b) Arrasto: VERDE sobre BRANCA + mastro a ré mais alto (obrigatório ≥ 50m). Com seguimento: + bordos e alcançado. Dia: AMPULHETA (2 cones pelos vértices).\n• REGRA 26(c) Outras Pescas: VERMELHA sobre BRANCA + AMPULHETA de dia. Se apetrecho > 150 m: 1 luz BRANCA 360° (noite) ou 1 CONE VÉRTICE PARA CIMA (dia) na direção do apetrecho!",
                "exam_tip": "MNEMÔNICOS DE OURO: 'Red over Green, sailing machine' | 'Green over White, trawling at night' | 'Red over White, fishing at night'. E lembre: pesca SÓ acende bordos/alcançado quando COM SEGUIMENTO na água!"
            }
        ],
        "caption": "Regras 25 e 26 do RIPEAM em 3D: Vela (tricolor / Red-Green), Arrasto (Green-White) e Pesca (Red-White + apetrecho >150m). #RIPEAM #COLREG #Regra25 #Regra26 #Pesca #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra25", "Regra26", "Vela", "Pesca"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-030-mines-anchor-aground",
        "created_at": "2026-12-15T22:12:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte C – Luzes e Marcas • Regras 27(c),(e),(f), 30 e 31",
            "pages": "Regras 27, 30, 31",
            "anchor_concept": "Varredura de Minas, Mergulho (Alfa), Fundeadas e Encalhadas"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 27(c/e/f), 30 e 31 • Minas, Mergulho, Fundeio e Encalhe",
                "prompt": "Memorize as luzes, marcas e distâncias de: (1) Varredura de Minas; (2) Mergulho em porte pequeno; (3) Fundeada (<50m, ≥50m, ≥100m); (4) Encalhada.",
                "media_url": "./content/posts/media/colregs-3d-030-rules27-30-31-mines-anchor-aground.png"
            },
            {
                "type": "answer",
                "title": "3 Verdes (1.000m) • Bandeira Alfa (1m) • Fundeio (50m/100m) • 3 Esferas",
                "body": "• 27(c) Reboque com RAM: luzes de REBOQUE (R.24) + luzes/marcas de RAM (R.27-b).\n• 27(e) Mergulho (porte pequeno): réplica rígida da bandeira 'A' (ALFA) do CIS com altura ≥ 1 m, visível 360°.\n• 27(f) Varredura de Minas: 3 luzes VERDES 360° (ou 3 ESFERAS) em cruz (1 no tope + 1 em cada lais da verga). Indica perigo aproximar-se a < 1.000 metros!\n• 30(a)-(c) Fundeada: 1 branca 360° a vante (ou 1 ESFERA de dia) + 1 branca a ré mais baixa (dispensável se L < 50 m). Iluminação de convés OBRIGATÓRIA se L ≥ 100 m.\n• 30(d) Encalhada: luzes de FUNDEIO + 2 luzes VERMELHAS 360° verticais; de dia: 3 ESFERAS pretas verticais (dispensada se L < 12 m).",
                "exam_tip": "COMPARE AS ESFERAS PRETAS: 1 Esfera = Fundeada (R.30-a) | 2 Esferas = Sem Governo NUC (R.27-a) | 3 Esferas verticais = Encalhada (R.30-d) | 3 Esferas em cruz = Varredura de Minas (R.27-f)!"
            }
        ],
        "caption": "Regras 27(c/e/f), 30 e 31 do RIPEAM em 3D: Varredura (1.000m), Bandeira Alfa, Fundeio (50/100m) e Encalhe (3 esferas). #RIPEAM #COLREG #Regra27 #Regra30 #Fundeio #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra27", "Regra30", "Fundeio", "Encalhe"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-031-sound-maneuver",
        "created_at": "2026-12-15T22:13:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte D – Sinais Sonoros e Luminosos • Regras 32, 33 e 34",
            "pages": "Regras 32–34",
            "anchor_concept": "Equipamentos Sonoros e Sinais de Manobra / Advertência"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 32, 33 e 34 • Apito, Sino, Gongo & Sinais de Manobra",
                "prompt": "Qual a duração dos apitos curto e longo (R.32), os portes de exigência de Apito/Sino/Gongo (R.33) e todos os sinais sonoros/luminosos da Regra 34?",
                "media_url": "./content/posts/media/colregs-3d-031-rules32-34-sound-maneuver.png"
            },
            {
                "type": "answer",
                "title": "Curto (~1s) • Longo (4–6s) • 12m/20m/100m • R.34 À Vista",
                "body": "• R.32: Apito curto (•) ≈ 1 segundo | Apito longo (–) = 4 a 6 segundos.\n• R.33: L ≥ 12 m (Apito) | L ≥ 20 m (Apito + Sino) | L ≥ 100 m (Apito + Sino + Gongo).\n• R.34(a) Manobra à vista: (•) Guino p/ Boreste | (• •) Guino p/ Bombordo | (• • •) Dou máquinas a ré.\n• R.34(b) Sinal luminoso de manobra: lampejos brancos ou amarelos (~1s) sincronizados com os apitos, alcance mínimo de 5 MN.\n• R.34(c) Canal estreito: (– – •) ultrapasso BE | (– – • •) ultrapasso BB | (– • – •) concordo.\n• R.34(d) Dúvida / Atenção: ≥ 5 apitos curtos e rápidos (• • • • •).\n• R.34(e) Curva com obstáculo visual: 1 apito longo (–); resposta do outro lado: 1 longo (–).",
                "exam_tip": "PEGADINHA DE PROVA: 3 apitos curtos (• • •) significa 'Estou dando MÁQUINAS A RÉ' (operating astern propulsion), e NÃO necessariamente que o navio já está se movendo para ré!"
            }
        ],
        "caption": "Regras 32, 33 e 34 do RIPEAM em 3D: durações, cortes de 12m/20m/100m e sinais de manobra à vista. #RIPEAM #COLREG #Regra33 #Regra34 #SinaisSonoros #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra32", "Regra33", "Regra34", "SinaisSonoros"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-032-fog-signals",
        "created_at": "2026-12-15T22:14:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte D – Sinais Sonoros • Regra 35",
            "pages": "Regra 35",
            "anchor_concept": "Sinais Sonoros em Visibilidade Restrita (Neblina)"
        },
        "format": "flashcard_carousel",
        "slides": [
            {
                "type": "question",
                "title": "Slide 1/3 • Regra 35 (Visibilidade Restrita)",
                "prompt": "Em visibilidade restrita (dia ou noite), memorize TODOS os sinais e intervalos da Regra 35: propulsão mecânica (com e sem seguimento), especiais (NUC/RAM/CBD/Vela/Pesca/Reboque), rebocado, fundeada, encalhada e praticagem.",
                "media_url": "./content/posts/media/colregs-3d-032-rule35-fog-signals.png"
            },
            {
                "type": "concept",
                "title": "Slide 2/3 • Sinais a Intervalos ≤ 2 Minutos (35-a até 35-f)",
                "body": "• 35(a) Propulsão mecânica COM seguimento: 1 longo (–) a cada ≤ 2 min.\n• 35(b) Propulsão mecânica SEM seguimento (parada): 2 longos (– –) com ~2s entre si, a cada ≤ 2 min.\n• 35(c) NUC, RAM, CBD, Vela, Pesca, Rebocando/Empurrando: 1 longo + 2 curtos (– • •) a cada ≤ 2 min.\n• 35(d) Pesca ou RAM FUNDEADA: continua soando (– • •) em vez do sino de fundeio!\n• 35(e) Rebocado (último tripulado): 1 longo + 3 curtos (– • • •) logo após o sinal do rebocador.",
                "media_url": "./content/posts/media/colregs-3d-032-rule35-fog-signals.png"
            },
            {
                "type": "trap",
                "title": "Slide 3/3 • Fundeio/Encalhe (≤ 1 Minuto) & Praticagem",
                "body": "• 35(g) Fundeada (intervalos ≤ 1 min): repique rápido de SINO por ~5s (+ GONGO ~5s a ré se L ≥ 100 m). Pode ainda soar (• – •) para advertir navio que se aproxima.\n• 35(h) Encalhada (intervalos ≤ 1 min): 3 BADALADAS distintas no sino + repique rápido 5s + 3 BADALADAS distintas (+ GONGO 5s se L ≥ 100 m).\n• 35(i) Praticagem em serviço: além de (a), (b) ou (g), pode soar 4 APITOS CURTOS (• • • •).",
                "exam_tip": "DUAS PEGADINHAS CLÁSSICAS: (1) Sinais de apito têm intervalo máximo de 2 MINUTOS; sino/gongo de fundeada/encalhada têm intervalo máximo de 1 MINUTO! (2) Pesca ou RAM fundeada NÃO toca sino — soa (– • •)!"
            }
        ],
        "caption": "Regra 35 completa em 3D: todos os sinais de neblina (≤ 2 min e ≤ 1 min) para memorização total! #RIPEAM #COLREG #Regra35 #VisibilidadeRestrita #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra35", "Neblina", "SinaisSonoros"],
        "difficulty": 3
    },
    {
        "id": "2026-12-15-sec7-colregs-033-distress",
        "created_at": "2026-12-15T22:15:00Z",
        "source": {
            "book": "RIPEAM-72 (DPC) / IMO COLREG 2018",
            "chapter": "Parte D – Regras 36 e 37 & Anexo IV",
            "pages": "Regras 36–37, Anexo IV",
            "anchor_concept": "Sinais para Chamar Atenção e Lista Completa de Sinais de Perigo"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Regras 36, 37 & Anexo IV • Atenção e Sinais de Perigo",
                "prompt": "Quais os limites do uso de holofote para chamar atenção (Regra 36) e quais são os sinais oficiais de perigo (Regra 37 + Anexo IV)?",
                "media_url": "./content/posts/media/colregs-3d-033-rules36-37-distress.png"
            },
            {
                "type": "answer",
                "title": "Holofote s/ Ofuscar • Foguetes Vermelhos, Fumaça Laranja, NC, SOS, GMDSS",
                "body": "• REGRA 36: Pode-se usar sinal luminoso/sonoro não confundível com os do RIPEAM, ou dirigir feixe de holofote para o perigo sem embaraçar/ofuscar outra embarcação (evitar luzes estroboscópicas de alta intensidade).\n• REGRA 37 & ANEXO IV (Sinais de Perigo — uso exclusivo em perigo real):\n  - Tiros/explosões a intervalos de ~1 minuto; som contínuo de aparelho de nevoeiro;\n  - Foguetes lançando estrelas VERMELHAS; foguete paraquedas / facho manual luz VERMELHA;\n  - Sinal fumígeno de fumaça LARANJA;\n  - Morse SOS (• • • – – – • • •); palavra MAYDAY; bandeiras NC (November sobre Charlie);\n  - Bandeira quadrada com uma esfera acima ou abaixo; chamas a bordo;\n  - Elevar e abaixar lenta e repetidamente os braços estendidos lateralmente;\n  - Alertas DSC (VHF Ch.70/MF/HF), Inmarsat, EPIRB e SART/AIS-SART.",
                "exam_tip": "ANEXO IV ITEM 3: Também são reconhecidos para busca aérea uma lona laranja com quadrado e círculo pretos (ou outro símbolo) e o marcador de corante na água!"
            }
        ],
        "caption": "Regras 36, 37 e Anexo IV do RIPEAM em 3D: holofote e todos os sinais oficiais de perigo (Distress Signals). #RIPEAM #COLREG #Regra36 #Regra37 #AnexoIV #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra36", "Regra37", "AnexoIV", "SinaisDePerigo"],
        "difficulty": 2
    },
    {
        "id": "2026-12-15-sec7-colregs-034-parts-ef-annexes",
        "created_at": "2026-12-15T22:16:00Z",
        "source": {
            "book": "IMO COLREG 2018 / RIPEAM-72",
            "chapter": "Partes E & F (Regras 38–41) e Anexos I & III",
            "pages": "Regras 38–41, Anexos I e III",
            "anchor_concept": "Isenções, Auditoria Obrigatória IMO (III Code) e Cotas Técnicas"
        },
        "format": "flashcard_flip",
        "slides": [
            {
                "type": "question",
                "title": "Partes E & F (Regras 38–41) + Anexos I e III",
                "prompt": "O que tratam as Partes E (Regra 38) e F (Regras 39–41) do COLREG 2018, e quais as principais cotas de posicionamento de mastros (Anexo I) e frequências de apitos (Anexo III)?",
                "media_url": "./content/posts/media/colregs-3d-034-rules38-41-annexes.png"
            },
            {
                "type": "answer",
                "title": "Isenções (1977) • Auditoria III Code (R.39–41) • Cotas Anexo I & III",
                "body": "• PARTE E (Regra 38 — Isenções): Para navios cuja quilha foi batida antes de 15/07/1977 (isenções permanentes de reposicionamento e temporárias de 4 e 9 anos).\n• PARTE F (Regras 39–41 — Adicionada pela Res. A.1085(28)): Verificação de Cumprimento — torna obrigatória a Auditoria dos Estados Membros da IMO (IMSAS) com base no Código III (Res. A.1070(28)).\n• ANEXO I (Luzes de Mastro em L ≥ 20 m): altura de vante entre 6 m e 12 m (≥ boca, sem exceder 12 m); a ≤ 1/4 L da proa; separação horizontal entre mastros ≥ 1/2 L (não precisa > 100 m); mastro de ré ≥ 4,5 m mais alto que o de vante. Telas das luzes de bordo: PRETO FOSCO.\n• ANEXO III (Frequência Fundamental do Apito): L ≥ 200 m (70–200 Hz, 2 MN) | 75–200 m (130–350 Hz, 1,5 MN) | 20–75 m (250–700 Hz, 1 MN).",
                "exam_tip": "FOCO DE PROVA RECENTE: A Parte F (Regras 39, 40 e 41) foi incorporada ao COLREG pela Resolução A.1085(28) para implementar as auditorias obrigatórias do Código III da IMO!"
            }
        ],
        "caption": "Partes E e F (Regras 38 a 41) + Anexos I e III do COLREG 2018 em 3D: fechando 100% do regulamento! #RIPEAM #COLREG #Regra38 #ParteF #AnexoI #AnexoIII #PSCPP",
        "tags": ["RIPEAM", "COLREGs", "Regra38", "ParteF", "AnexoI", "AnexoIII"],
        "difficulty": 3
    }
]


def main():
    for p in POSTS:
        post_obj = {
            "id": p["id"],
            "created_at": p["created_at"],
            "batch_cycle": 1,
            "persona_id": "ripeam.colregs",
            "section_id": "sec-7",
            "source": p["source"],
            "format": p["format"],
            "slides": p["slides"],
            "infographic": None,
            "video": None,
            "caption": p["caption"],
            "tags": p["tags"],
            "difficulty": p["difficulty"],
        }
        out_file = POSTS_DIR / f"{p['id']}.json"
        out_file.write_text(json.dumps(post_obj, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"Wrote {out_file.name}")

    total_posts = len(list(POSTS_DIR.glob("*.json")))
    state = json.loads(STATE_PATH.read_text(encoding="utf-8"))
    state["total_study_posts"] = total_posts
    state["last_generated_at"] = "2026-12-15T22:16:00Z"
    STATE_PATH.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Updated state.json: total_study_posts={total_posts}")


if __name__ == "__main__":
    main()
