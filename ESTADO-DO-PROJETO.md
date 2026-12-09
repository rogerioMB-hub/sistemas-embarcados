# Estado do projeto

> Leia este arquivo ao retomar o trabalho.

**Última atualização:** 09/12/2026 (fim do dia)

## ▶ Retomar aqui (10/12)
1. Esboço do **Módulo 4 — Por dentro do microcontrolador** (sem código; vídeos já mapeados em VIDEOS.md).
2. Depois: Módulo 5 = migração do **MC01** (ler os repositórios `rogerioMB-hub/minicurso_0X-embarcados` direto pelo GitHub).
3. Pendências com o professor: carga horária (núcleo × aprofundamento); link do projeto Wokwi da 3.8; resumos dos vídeos de registradores, latch e FF D; validar as 4 ferramentas 🧰.
4. Ordem de módulos proposta: 4 µC por dentro · 5 primeiros programas (MC01) · 6 periféricos internos (novo) · 7 saídas visuais (MC05) · 8 UART (MC02) · 9 I2C/SPI (MC03, MC04) · 10 ESP-NOW (MC06).

## Feito
- Esboço v2 aprovado (4 módulos, ferramentas fechadas nos Módulos 1 a 3, vídeos do canal mapeados).
- Esqueleto do repositório, GUIA-CONSTRUCAO, este arquivo.
- Módulo 1: aulas 1.1 a 1.4 (rascunho) e a ferramenta 🧰 Conversor de bases.

## Pendente imediato
- [x] IDs dos vídeos do Módulo 1 aplicados.
- [x] Aula 1.2: vídeos mantidos inteiros (nota: 2#6 foca no binário a partir de 1:40).
- [ ] Validar a ferramenta `ferramentas/conversor-bases.html`.
- [x] Banner provisório (Pillow, estilo dos minicursos). Pode ser trocado por versão do Gemini/ChatGPT.
- [ ] Criar o repositório no GitHub e confirmar o nome (`sistemas-embarcados`?).
- [ ] Lista de exercícios do Módulo 1 com gabarito.

## Módulo 2 — esboço aprovado (09/12/2026)

| Aula | Tema | Prática |
|---|---|---|
| 2.1 | O que é lógica combinatória | — |
| 2.2 | Portas E, OU, NÃO (TV, símbolo, equivalente elétrico, operadores) | simulador de portas |
| 2.3 | Equação → TV (TV serve para qualquer circuito) | Gerador de TV |
| 2.4 | Circuito ↔ equação | Logic Circuit / simulador |
| 2.5 | TV → equação (soma de produtos) | Gerador de TV (inverso) |
| 2.5-extra | Simulando: Logic Circuit e Tinkercad TTL | Tinkercad |
| 2.6 | Postulados | Gerador de TV |
| 2.7 | Propriedades e identidades auxiliares (De Morgan) | Gerador de TV |
| 2.8 | Simplificação: postulados reduzem, propriedades organizam | Gerador de TV |
| 2.9 | Códigos (BCD, Gray, Excesso-3 — a confirmar) | — |
| 2.10 | Decodificadores (2→4, BCD→7seg, 74xx138), sem simplificar | 7 segmentos |
| 2.11 | Karnaugh 1: construção e transferência da TV | Treinador de Karnaugh |
| 2.12 | Karnaugh 2: agrupamentos e continuidades | Treinador |
| 2.13 | Karnaugh 3: do grupo para o termo + exercícios | Treinador |
| 2.14 | Karnaugh nos decodificadores (BCD→7seg simplificado) | Treinador |

Ordem de produção: Gerador de TV → aula piloto 2.2 (novo padrão, para aprovação) → 2.1, 2.3–2.8 → Treinador → 2.9–2.14.

## Feito em 09/12 (tarde)
- 🧰 Gerador de tabela verdade (testado: 407 expressões aleatórias + ida e volta tabela→equação, 0 falhas) — **validar**.
- 🧰 Simulador de portas E/OU/NÃO (chaves, lâmpada, símbolo, TV) — **validar**.
- Aula piloto 2.2 no novo padrão + 2 desenhos SVG — **aprovada** (formato).

## Próximo
- **Módulo 2 completo** (2.1–2.14 + 2.5 extra) em 09/12. Professor revisar.
- Treinador de Karnaugh testado: solução mínima conferida contra busca exaustiva em 120 mapas aleatórios (com X), 0 divergências. **Validar.**
- Códigos da 2.9 conferidos com o vídeo Códigos I (BCD, Excesso-3, Gray; 7 segmentos na 2.10). ✅
- NAND/NOR incluídas na 2.2 como combinação E+NÃO / OU+NÃO. ✅
- Vídeos com Arduino: só teoria, com aviso explícito (regra no GUIA). ✅

## Módulo 3 — esboço aprovado (09/12)
3.1 o que é sequencial · 3.2 FF RS em detalhe · 3.3 RS com clock (bloco) · 3.4 JK + Preset/Clear · 3.5 mestre-escravo e borda · 3.6 T e D (+ latch) · 3.7 registradores (→ 74HC595) · 3.8 contadores/divisores + **ESP32 caixa-preta no Wokwi** (contador no 74HC595, sem mostrar código).
Ferramenta: simulador de flip-flops com diagrama de tempo desenhado a cada clique.
Sem limite rígido de aulas. Links dos vídeos de FFs: ✅ (VIDEOS.md). Resumos com minutos: opcionais.
- Feito: simulador de flip-flops (testado: RS, RS com clock, JK toggle + Clear, T, D) e aulas 3.1, 3.2. RS refeito com NÃO-E + inversores (como nos vídeos do professor; proibido = Q = Q̄ = 1). Aulas 3.3 a 3.8 feitas. **Módulo 3 completo** (09/12).
- 3.7 e 3.8 sem trechos de vídeo (professor tentando resumos de registradores, latch e D pelo Gemini).
- Projeto Wokwi `wokwi/contador-74hc595/` (ESP32 GPIO23/18/19 → 74HC595 → 8 LEDs, conta 0–255 a cada 0,5 s). **Professor: montar no Wokwi, validar, e me passar o link** (vai para a 3.8 e assets/wokwi-links.md).

## Decisões do professor (09/12, 15:39)
- Animações: passo a passo controlado pelo aluno; GIF só parando em até 5 s, com quadros estáticos ao lado. ✅
- Wokwi no Módulo 2: seguir com o simulador próprio. ✅
- Adaptar o Módulo 1 ao novo padrão. ✅ feito: tempo/roteiro, 5 desenhos SVG, exercícios em degraus, 📚 Para saber mais, dica do resumo no YouTube.
- Professor vai procurar: IDs dos vídeos Dúvidas #03 e Tinkercad; edições dos livros na biblioteca.

## Decisão estratégica (09/12, 17:15)
- **Os minicursos MC01–MC06 serão substituídos por este repositório.** O conteúdo deles será **migrado** (não apenas linkado) e adaptado ao novo padrão (acessibilidade, tempo/roteiro, 🟢🟡🔴, referências, vídeos).
- Enquanto a migração não termina, os minicursos continuam no ar. Ao final, cada minicurso recebe um aviso apontando para a disciplina.

## Novas diretrizes (09/12/2026)
- Acessibilidade TDAH/TEA (DUA), desenhos SVG, animações controladas pelo aluno, referências verificadas — ver GUIA-CONSTRUCAO.
- Módulo 1 foi feito antes dessas diretrizes: **adaptar depois** que a aula piloto 2.2 for aprovada (tempo/roteiro, desenhos, degraus nos exercícios, 📚 Para saber mais).

## Mapeamento dos vídeos (playlist de Eletrônica Digital)

| Tópico | Vídeo |
|---|---|
| 1.1 | Sistemas de numeração (1#6): sistema decimal e formação de numerais |
| 1.2 / 1.4 | (2#6): qualquer base → decimal |
| 1.2 / 1.3 | (3#6): decimal → base qualquer |
| 1.3 | (4#6): conversão rápida binário↔hexa e binário↔octal |
| 🧰 M1 | (5#6) e (6#6): planilhas |
| 2.2 | Portas lógicas E, OU e NÃO |
| 2.3 | Tabela verdade a partir de equação · Dúvidas #03 |
| 2.4 | Equação a partir de circuito · Circuitos a partir de equações |
| 2.5 | Equação a partir de tabela verdade |
| 2.6–2.8 | Teoremas da álgebra booleana · Teoremas de De Morgan |
| 2.9 | Códigos (parte I) |
| 2.10 | Códigos (parte II) · Códigos (parte III) 74xx138 |
| 2.11 | Mapas de Karnaugh (parte I e II) |
| 🧰 M2 | Logic Circuit · Tinkercad TTL |
| 3.2 | FF RS · RS com clock · JK · JK Preset/Clear · Master/Slave |
| 3.3 | FFs T e D · FF D (introdução) · Latch |
| 3.4 | Registradores de deslocamento |
| 4.2 | Memórias: expansão de endereços (parte I) |
| 4.7 | 74HC595 com Arduino (só o trecho de teoria) |
| Exercícios | Resolução das provas do 1º bimestre (2022) |

## IDs dos vídeos (youtu.be/ID)

| Vídeo | ID |
|---|---|
| Numeração 5#6 (planilhas, base → decimal) | bOrNGpmgJPw ✅ aplicado |
| Numeração 6#6 (planilhas, decimal → base) | 7BJs387XZ2o ✅ aplicado |
| Numeração 1#6 | 71VUgjdIS8U ✅ |
| Numeração 2#6 | oozUWq7uWe8 ✅ |
| Numeração 3#6 | faXwjHwmtI8 ✅ |
| Numeração 4#6 | 7lIRMD2Q-to ✅ |
| Portas E, OU, NÃO | 1ju5MyIFjD4 |
| Simulando com Logic Circuit | tpCRCtG8QYY |
| TV a partir de equação | yRWL_Eg2ghU |
| Circuitos a partir de equações | fO-P9bS3Sqc |
| Equação a partir de circuito | xjUAkbFar50 |
| Equação a partir de TV | uImBpgFBylY |
| Teoremas da álgebra booleana | 8mZhkvgO23w |
| Teoremas de De Morgan | VQXLuodRhg8 |
| Karnaugh parte I | 9utSVAJsyQs |
| Karnaugh parte II | O8ci61EfWEI |
| Códigos parte I | LbjFctXXovI |
| Códigos parte II (decodificadores) | W1AtIoAacjA |
| Códigos parte III (74xx138) | a2Wh_rh0D7Y |
| FF RS | PJ0CZQNGN-g |
| FF RS com clock | QiwH0fshlIQ |
| FF JK com Preset e Clear | Y4M8TZ0qCbw |

Tinkercad TTL: 14K8QGbMeek ✅ confirmado pelo professor.

Dúvidas #03: vczWMybMCYU ✅ (aula 2.3).

Módulo 4 — vídeo "Sistemas microcontrolados e microprocessados" (Lpu1YhLejHg, ~17 min) ✅ informado pelo professor:
- 0:57–6:43 microprocessador: CPU, unidade de controle, registradores, ULA → **aula 4.3** (e 4.2 registradores)
- 6:44–9:44 microcontrolador ("canivete suíço": memória, temporizadores, conversores) → **aula 4.3**
- 9:45–12:35 barramentos de dados, endereços e controle → **aula 4.1/4.3**
- 12:36–15:19 von Neumann × Harvard → **aula 4.1**
- 15:20–16:54 exemplo Arduino (8 bits, Harvard) → 4.1/4.4 (comparativo)
- Usar links com `?t=` (ex.: https://youtu.be/Lpu1YhLejHg?t=756 para Harvard).

Karnaugh parte I (9utSVAJsyQs): trechos aplicados nas aulas 2.11 (01:23, 06:35, 22:39), 2.12 (06:59, 31:48) e 2.13 (07:04). ✅

Karnaugh parte II (O8ci61EfWEI): trechos na 2.13 (0:24, 1:43, 3:22, 5:11). O vídeo usa AB nas linhas e C nas colunas no mapa de 3 variáveis → nota na 2.11 e na 2.13. Termos "laço" e "empréstimo" incluídos como sinônimos na 2.12.

Teoremas (8mZhkvgO23w): 2.6 → 0:26–8:20; 2.7 → 8:24–12:50 e 13:46; 2.8 → 13:46–fim. ✅

Códigos I (LbjFctXXovI): 2.9 → 1:23, 4:41, 7:13, 10:27; 2.10 → 14:00. ✅

Códigos II (W1AtIoAacjA): 2.10 → 00:21, 12:16 (7442), 15:34; 2.14 → 02:22, 07:00 (Excesso-3 com X). 7442 incluído na 2.10. ✅

Faltam: FFs JK, Master/Slave, FFs T e D, FF D intro, Latch, Registradores de deslocamento, 74HC595, Provas 2022, Memórias.

## Levantamento do canal (Gemini, 09/12) — vídeos candidatos fora da playlist

> Links de todos os vídeos úteis estão em **VIDEOS.md** (09/12).

**Módulo 2**
- O vídeo de portas lógicas também mostra **NAND e NOR** → considerar incluir na 2.2 ou na 2.7 (De Morgan).
- Resolução das provas do 1º bimestre (2022) → `exercicios/`.

**Módulo 4 — sem código (podem entrar cedo)**
- Sistemas microcontrolados: uma breve introdução (Lpu1YhLejHg) → 4.1/4.3 ✅ já mapeado
- Memórias: expansão de endereços (parte I) → 4.2 (aprofundamento)
- Conhecendo o ESP32: falando (bem) dele (20:33) → **4.4b**
- Hands On da placa Raspberry Pi Pico (8:05) → **4.4c**; Soldando barras de pinos no Pi Pico (4:48) → 4.4c
- Primeiro contato com a bluepill – STM32 (21:21; código C a partir de 03:48) → 4.4 (comparativo, só o início)
- Aquisição e processamento de sinais: conversão A/D partes I e II (teoria) → aula de ADC
- Controle de velocidade de motor CC com PWM e MOSFET; MOSFETs tipo intensificação: condições de projeto → aula de PWM (teoria/hardware)
- Arduino Básico #15: teoria da comunicação serial → UART (só teoria)

**Módulo 4 — MicroPython (linguagem do curso)**
- Raspberry Pi Pico: programando com MicroPython e Thonny – pisca-led (18:17) → **4.5** (instalação, firmware, primeiro programa)
- Raspberry Pi Pico e o laço FOR (MicroPython) (5:24) → 4.5/4.6
- Utilizando duas instâncias do Thonny (2:25) → trilhas UART/I2C
- Comunicação de duas Pico por I2C (2:00, não listado) → trilha I2C (MC03)

**Módulo 4 — em C/Arduino (usar só trechos de teoria, se usar)**
- Arduino básico #2 (placa Uno R3, sem código) → comparativo de placas
- Arduino básico #4 (teoria de quantização) → ADC
- Arduino básico #8 (PWM) → PWM
- 74HC595 com Arduino → 4.7 (só a teoria)
- Techno drops 010 (timer, prescaler — STM32) → aula de timers (só a ideia de prescaler)

## A produzir (sem vídeo)
2.1 · 2.8.c (identidades auxiliares) · 2.11.c (MK nos decodificadores) · 3.1 · 3.5 (contadores) · 4.1–4.5 · 4.8+ (ADC, PWM, interrupções, timers).

## Ferramentas planejadas
- [x] Conversor de bases (passo a passo)
- [ ] Gerador de tabela verdade
- [ ] Treinador de Karnaugh
