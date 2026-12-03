# Histórico de versões

## v1.0 · 2026-12-02 · Lançamento
- Primeira versão pública do Laboratório de Hunts
- Configurações novas começam sem pokémon, sem hunt e sem bônus de XP
- Nova aba Ajudar: como copiar as mensagens de mapa e de spawns do jogo para enviar ao desenvolvedor
- Abas Mapas e Calibrar, coluna Mapa das listas de hunts, card Mapa e ritmo e importação do jogo no Prey ocultos da interface

## v33 · 2026-12-02 · Torre com dados do jogo
- Torre: espécies de cada andar, chefes e acompanhantes agora vêm dos dados do jogo (torre-dados.mjs) por rotação, sem sorteio de espécie
- Níveis dos andares conferidos com a fórmula do jogo; tempo de espera do primeiro golpe do selvagem recalibrado (0,4 s)

## v32 · 2026-12-02 · Aba Torre Eterna
- Nova aba Torre: equipe de até 5 pokémon sem cura, 100 andares com níveis, selvagens e chefes da rotação, e a chance de vencer cada andar-alvo (10 a 60 e a Torre inteira), com tempo e XP
- Equipe importável de uma gravação, da ficha ou do pokémon de Configurar; ordem de entrada ajustável
- Calibrada com 3 subidas reais (andares 10 e 11): golpes sofridos, dano e tempo por andar

## v31 · 2026-12-02 · Poções calibradas
- O selvagem só revida depois de ~250 ms encostado no herói: poções/h e dano sofrido agora batem com as gravações Victreebel × Gastrodon (1 h)

## v30 · 2026-12-02 · Estágio automático
- O estágio evolutivo (1ª/2ª/3ª) da hunt vem da Pokédex (nível de captura 20/40/100) e muda a chance de captura e de pedras sozinho
- Preço de venda ao NPC usa o nível de captura da Pokédex

## v29 · 2026-12-02 · Gastrodon e calibração de 1 h
- Mapa gerado_agua_06 e hunt de Gastrodon adicionados (início e spawns da gravação)
- Calibração com a gravação Victreebel × Gastrodon (1 h): abates 875 vs 882 reais, gold 3,51 mi vs 3,53 mi, poções 41 vs 37

## v28 · 2026-12-01 · Simulação em duas colunas
- Aba Simulação: campos à esquerda e um grande painel Resultados à direita; busca, análises e simulações mostram tudo nele (no celular o painel vem primeiro)

## v27 · 2026-12-01 · Busca por critério e painéis
- Aba Comparar renomeada para Simulação
- Encontrar a melhor hunt: caixas para escolher XP/h, Gold/h, Gold com drop/h, Abates/h e Lucro com drop/h; só os marcados são otimizados
- Gold com drop mostra o total, a venda de pokémon e a venda de itens
- O ± usa a mesma unidade (k, mi, bi) do valor principal, com explicação
- Pedras em ordem alfabética, campos de preço menores com o nome em destaque
- Todos os painéis podem ser minimizados (clique no título)

## v26 · 2026-12-01 · Gold com drop
- Nova análise Gold com drop/h e Lucro com drop/h: venda das capturas ao NPC + pedras de evolução pelo preço mediano, por esperança (sem custo extra)
- Preços das pedras em Configurar e importáveis de precos-pedras.txt (pasta ou arquivo); qualidade média ajustável
- Gold com drop também na busca da melhor hunt

## v25 · 2026-12-01 · Encontrar a melhor hunt
- Comparar: busca o maior XP/h, gold/h e abates/h entre todas as hunts cadastradas em menos de 1 minuto
- Funil em três etapas: triagem curta de todas, simulações maiores nas melhores e 1 h repetida nos finalistas
- Filtro por região e por mapa carregado, botão Parar e conferência das 5 primeiras
- Teste com 492 hunts: o 1º de cada categoria igual ao da referência longa, em 35 a 42 s

## v24 · 2026-11-29 · Ordem do ciclo: andar, selvagens, golpe
- Em cada ciclo o meu pokémon anda, depois os selvagens se movem e só então sai o golpe (medido nas gravações)
- O golpe pode sair no mesmo ciclo em que o pokémon chega ao lado do alvo
- Na hunt de Rampardos o primeiro Z-Move agora acerta 3 em 94% das simulações (antes 2 em todas)

## v23 · 2026-11-29 · Importar ficha corrigido
- Importar ficha lê a tabela com a coluna Refino (e aplica o refino)
- A ficha também preenche Z-Move, categoria e disco AoE
- Z-Move e AoE agora ficam no card Meu pokémon, abaixo de Shiny e Lendário

## v22 · 2026-11-29 · Z-Move e disco AoE
- Z-Move em Configurar: tipo e categoria; poder 2800, recarga de 60 s com desconto da Speed, 3×3 em volta do alvo
- Disco AoE: os golpes acertam todos até 5 casas do pokémon (Investida continua em um alvo); ainda sem gravação para conferir
- Ao vivo desenha a área atingida; os resultados indicam Z-Move e AoE; Calibrar importa os dois da mensagem de estado
- Mapa gerado_pedra_03 e hunt de Rampardos; conferido: 54,2 abates no simulador contra 55 no jogo

## v21 · 2026-11-29 · Avisos na comparação, buffs e recargas
- Na comparação, cada resultado avisa quando falta o mapa, a posição inicial ou os spawns (nada aparece se estiver completo)
- Os resultados mostram o Prey e o bestiário que valem para cada hunt
- Ao vivo mostra a recarga de cada golpe já com o desconto da Speed
- O app conhece o mapa que o jogo usa em cada hunt (ritmo.js, jogo 1.409.0) e avisa na aba Mapas quando difere do seu hunts.txt

## v20 · 2026-11-29 · Lista atual de hunts e agro padrão 34
- hunts.txt atualizado (494 blocos, 491 hunts)
- Agro padrão passa de 21 para 34 casas (igual ao Gabite)
- Mapa do Chimchar (gerado_fogo_09)

## v19 · 2026-11-29 · Alcance de agro por hunt
- Selvagem só persegue dentro do alcance de agro; fora dele passeia devagar
- Configurar > Mapa e ritmo: alcance horizontal e vertical editáveis (padrão 21x21); campo agro no hunts.txt
- Hunts e mapas de Monferno, Gabite, Staravia e Piplup; Chimchar sem arquivo de mapa

## v18 · 2026-11-29 · Filtro por região e Prey sem bônus
- Comparar: filtro por região (Kanto a Paldea e Outland); ao escolher a região, todas as hunts dela ficam marcadas
- Prey vem sem nenhum bônus por padrão (nova opção Nenhum)

## v17 · 2026-11-28 · XP por nível e análise de hunts escolhidas
- XP base do pokémon preenchida automaticamente pelo nível da hunt (níveis 1 a 5000)
- Comparar: novo campo para analisar só as hunts adicionadas nele
- Comparar: botões Selecionar todas e Desmarcar todas; listas recolhíveis

## v16 · 2026-11-28 · Comparar hunts e Bestiário direto
- Aba Comparar: escolha hunts de vários pokémons e veja qual rende mais XP, lucro e gold por hora
- Coluna Itens/h e linha Custo de itens /h removidas; o custo continua descontado do lucro
- Configurar começa por Meu pokémon, Hunt e Bônus
- Bestiário: opção de informar o % de dano direto por elemento
- Pacotes entregues com a versão no nome

## v15 · 2026-11-27 · Caminho igual ao do jogo
- Selvagens seguem o caminho mais curto desviando de paredes e uns dos outros; só andam ao acaso quando não há caminho
- Herói mira o selvagem mais perto em linha e usa a mesma busca de caminho do jogo
- Regras medidas em duas gravações de 15 minutos do Buizel e conferidas nas do Cranidos
- O campo Desvio dos selvagens foi removido

## v14 · 2026-11-27 · Prey e Bestiário
- Duas cartelas do Prey: Dano, Defensivo, Capture Boost e Spawn, de 1 a 5 estrelas
- Extras do Spawn divididos entre os bandos de selvagens
- Bestiário: dano a mais por tipagem, contando os abates feitos na simulação
- Cartelas e abates importados das mensagens de estado do jogo
- Capturas esperadas por hora e comparação pronta entre os bônus do Prey
- A chave prey do hunts.txt deixou de ser usada

## v13 · 2026-11-27 · Selvagens como na gravação do Buizel
- Selvagens distantes nem sempre vão pelo caminho mais curto: Buizel 35%, demais hunts 15%
- Novo campo Desvio dos selvagens (%) na aba Configurar e chave desvio no hunts.txt

## v12 · 2026-11-27 · Mapa do Buizel
- Buizel usa o mapa corsola do jogo: início, 12 spawns fixos e 7 posições de extras conferem com quadrados livres

## v11 · 2026-11-27 · Movimento dos selvagens
- Selvagens longe do herói andam sem parar
- Sem caminho livre (parede ou selvagem na frente), andam sem rumo
- O caminho desvia dos selvagens parados ao lado do herói
- Chegada pela diagonal na proporção medida nas gravações do Cranidos

## v10 · 2026-11-27 · Pasta de mapas e GitHub
- A pasta mapas/ e o hunts.txt entram no app quando ele é gerado, sem enviar arquivos pela tela
- atualizar.bat e atualizar.sh geram e abrem o app no computador
- Ação do GitHub gera o app a cada envio e pode publicá-lo no GitHub Pages
- A aba Mapas lista os mapas citados que faltam na pasta

## v9 · 2026-11-27 · Biblioteca de mapas e hunts
- Aba Mapas: carrega vários mapas com um só collision.json
- Documento de hunts liga pokémon, mapa, início, spawns, extras do Prey, nível e XP
- A caixa das coordenadas vem do arquivo do mapa, sem precisar de gravação
- Comparar cria um cenário por hunt cadastrada
- Importar uma gravação gera o bloco da hunt

## v8 · 2026-11-27 · Ponto de início
- Toda simulação começa e recomeça no ponto de início do mapa; antes, um mapa salvo sem início sorteava o lugar
- Buizel começa em (67,11) também em mapas importados
- Marcador do início no mapa e pausa de 1 s ao iniciar ou reiniciar

## v7 · 2026-11-27 · Spawns do Buizel e Prey
- Buizel começa em (67,11) e usa os 12 pontos de spawn observados em 15 ondas
- Spawns extras do Prey, nas posições observadas ou a 2 ou 3 passos de um ponto fixo
- Importação de gravação separa pontos fixos de extras (3 ondas ou mais)
- Depois de voltar do Centro, o pokémon recomeça no início do mapa
- O mapa do Buizel ainda não tem paredes

## v6 · 2026-11-26 · Mapa completo e controle de versão
- Mapa gerado_pedra_11 completo embutido, a partir do arquivo do jogo e do collision.json
- Capturas antigas e parciais desse mapa deixam de substituir o completo
- Número da versão e histórico visíveis no app
- Conferência com a segunda gravação da hunt de Cranidos
- Nível padrão do Venusaur: 1718

## v5 · 2026-11-26 · Importar o mapa do jogo
- Calibrar lê o arquivo do mapa junto com o collision.json

## v4 · 2026-11-26 · Regras medidas na gravação
- Ondas de 9 selvagens em pontos fixos, 2,75 s após a última morte
- Só o selvagem atacado revida
- Importação lê pokémon, bônus de XP e limite de poção
- Desmaio com revive não tira XP

## v3 · 2026-11-26 · Movimento em grade
- Passos de 500 ms (seu pokémon) e 750 ms (selvagens), em 4 direções
- Selvagens sempre vêm até o jogador
- Mapas importados podem ser salvos por nome

## v2 · 2026-11-25 · Pokédex e calibração
- Escolha do pokémon e da hunt pela Pokédex
- XP por abate com bônus e custo das bolas no lucro

## v1 · 2026-11-25 · Primeira versão
- XP, gold, poções e mortes, com visão ao vivo e comparação de cenários
