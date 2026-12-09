---
layout: default
title: "2.10 — Decodificadores"
---

# 2.10 — Decodificadores

> ⏱️ **Tempo estimado:** 40 minutos (pode ser dividida em duas sessões: 2→4 e 74138 / BCD → 7 segmentos)
>
> 📋 **Roteiro:** 1. Objetivos → 2. O que é um decodificador → 3. Decodificador 2→4 → 4. O CI 74138 → 5. O CI 7442 → 6. BCD → 7 segmentos → 7. Vídeos → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar o que faz um **decodificador**;
- montar a tabela e as equações de um decodificador **2 → 4**;
- ler a tabela dos CIs **74138** e **7442**;
- montar a tabela de um decodificador **BCD → 7 segmentos**.

---

## 💡 Conceito

### O que é um decodificador

O **decodificador** faz o caminho contrário do codificador: recebe um **código** e ativa a **saída correspondente**.

### Decodificador 2 → 4

Duas entradas (A, B) e quatro saídas (Y0 a Y3). Aqui **A é o bit mais significativo**: AB = 10 vale 2. Só **uma** saída fica em 1: a do número formado por A e B.

| A | B | Y0 | Y1 | Y2 | Y3 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | **1** | 0 | 0 | 0 |
| 0 | 1 | 0 | **1** | 0 | 0 |
| 1 | 0 | 0 | 0 | **1** | 0 |
| 1 | 1 | 0 | 0 | 0 | **1** |

Pela soma de produtos (aula 2.5), cada saída tem **um único termo**:

- Y0 = <span class="ov">A</span>·<span class="ov">B</span>
- Y1 = <span class="ov">A</span>·B
- Y2 = A·<span class="ov">B</span>
- Y3 = A·B

**Uso típico:** escolher **qual** dispositivo está ativo — por exemplo, qual chip de memória ou qual display.

### O CI 74138: decodificador 3 → 8

O 74138 é um decodificador pronto, em circuito integrado:

- **3 entradas** de seleção (A, B, C) → **8 saídas** (Y0 a Y7). ⚠️ Atenção: no 74138, **C é o bit mais significativo** e **A é o menos significativo** (ao contrário do nosso decodificador 2 → 4). CBA = 110 seleciona Y6;
- as saídas são **ativas em nível baixo**: a saída escolhida vai para **0**, e as outras ficam em **1**;
- tem **3 entradas de habilitação** (G1, <span class="ov">G2A</span>, <span class="ov">G2B</span>). O CI só funciona com G1 = 1, <span class="ov">G2A</span> = 0 e <span class="ov">G2B</span> = 0. Caso contrário, todas as saídas ficam em 1.

> ⚠️ "Ativa em nível baixo" é muito comum em CIs. A barra no nome do pino (como <span class="ov">G2A</span>) avisa isso.

### O CI 7442: BCD → decimal

Recebe um número em **BCD** (4 bits) e ativa **uma de 10 saídas** (0 a 9) — uma para cada algarismo.

- As saídas são **ativas em nível baixo**, como no 74138: a saída escolhida vai para **0**.
- Para os códigos que **não existem** em BCD (1010 a 1111), **nenhuma** saída é ativada.

> ⚠️ Na montagem com LEDs, por causa do nível baixo, o LED acende quando a saída vai para 0: ligue o **anodo** do LED (com resistor) no positivo e o **catodo** na saída do CI. O vídeo mostra essa montagem.

### Decodificador BCD → 7 segmentos

Um **display de 7 segmentos** mostra algarismos acendendo segmentos chamados **a** a **g**.

![Display de 7 segmentos com os segmentos a até g nomeados, e os algarismos de 0 a 9 com os segmentos acesos](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/display-7seg.svg)

O decodificador recebe o **BCD** (A, B, C, D — com A de peso 8) e liga os segmentos certos. Tabela para display de **catodo comum** (1 = segmento aceso):

| Dígito | A | B | C | D | a | b | c | d | e | f | g |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 |
| 1 | 0 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 |
| 3 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 1 |
| 4 | 0 | 1 | 0 | 0 | 0 | 1 | 1 | 0 | 0 | 1 | 1 |
| 5 | 0 | 1 | 0 | 1 | 1 | 0 | 1 | 1 | 0 | 1 | 1 |
| 6 | 0 | 1 | 1 | 0 | 1 | 0 | 1 | 1 | 1 | 1 | 1 |
| 7 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 0 | 0 | 0 | 0 |
| 8 | 1 | 0 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 1 | 1 |
| 9 | 1 | 0 | 0 | 1 | 1 | 1 | 1 | 1 | 0 | 1 | 1 |

> Há displays em que o 6 e o 9 aparecem sem "rabinho" (sem o segmento a no 6, ou sem o d no 9). Nesta tabela usamos a versão **com** rabinho.

**Equação do segmento a (soma de produtos, sem simplificar):** o segmento a acende nos dígitos 0, 2, 3, 5, 6, 7, 8 e 9:

a = <span class="ov">A</span>·<span class="ov">B</span>·<span class="ov">C</span>·<span class="ov">D</span> + <span class="ov">A</span>·<span class="ov">B</span>·C·<span class="ov">D</span> + <span class="ov">A</span>·<span class="ov">B</span>·C·D + <span class="ov">A</span>·B·<span class="ov">C</span>·D + <span class="ov">A</span>·B·C·<span class="ov">D</span> + <span class="ov">A</span>·B·C·D + A·<span class="ov">B</span>·<span class="ov">C</span>·<span class="ov">D</span> + A·<span class="ov">B</span>·<span class="ov">C</span>·D

**8 termos com 4 variáveis cada** — e isso para **um** segmento só! Fazer isso para os 7 segmentos daria um circuito enorme.

> 🔑 Simplificar essas equações pela álgebra seria trabalhoso. É aqui que entram os **Mapas de Karnaugh** (aulas 2.11 a 2.13). Na aula 2.14 voltamos a este display.

---

## 🎬 Vídeos

- 🎬 [Códigos (parte I) — 14:00: o código de 7 segmentos e o display de catodo comum](https://youtu.be/LbjFctXXovI?t=840)
- 🎬 Códigos (parte II - decodificadores) — trechos desta aula:
  - [00:21 — decodificação BCD → 7 segmentos](https://youtu.be/W1AtIoAacjA?t=21) (até 02:10)
  - [12:16 — o CI 7442: BCD → decimal](https://youtu.be/W1AtIoAacjA?t=736)
  - [15:34 — montagem prática: saídas ativas em nível baixo e os LEDs](https://youtu.be/W1AtIoAacjA?t=934)

  *(Os trechos de 02:22 e 07:00 usam Mapas de Karnaugh e ficam para a aula 2.14.)*
- 🎬 [Lógica combinatória: códigos (parte III - decodificadores) - 74xx138](https://youtu.be/a2Wh_rh0D7Y) — 7 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

No decodificador 2 → 4, as entradas são A = 1 e B = 0. Qual saída acende?

1. AB = 10 em binário = **2**.
2. Acende **Y2**. Confira pela equação: Y2 = A·<span class="ov">B</span> = 1·<span class="ov">0</span> = 1·1 = **1**. ✔️
3. As outras ficam em 0. Por exemplo: Y3 = A·B = 1·0 = 0.

---

## 🧰 Pratique

No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), aba **Tabela → Equação**, escolha 4 variáveis e marque S = 1 nas linhas do segmento **b** (0, 1, 2, 3, 4, 7, 8, 9). Veja o tamanho da soma de produtos.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Num decodificador 2 → 4, qual saída fica ativa quando A = 0 e B = 1?

**2.** Quais segmentos acendem para mostrar o número 4?

🟡 **Aplicando**

**3.** Monte a tabela de um decodificador **3 → 8** (saídas ativas em nível alto) e escreva as equações de Y0 e Y5.

**4.** No 74138 habilitado, as entradas são C = 1, B = 1, A = 0 (C é o bit mais significativo). Qual saída vai para 0?

🔴 **Desafio**

**5.** Escreva a soma de produtos (sem simplificar) do segmento **e**. Quantos termos ela tem?

**6.** Por que o 74138 tem três entradas de habilitação? Pense em como ligar dois deles para formar um decodificador 4 → 16.

---

## 📌 Resumo

- **Decodificador:** recebe um código e ativa a saída correspondente.
- **2 → 4:** cada saída é um único termo E.
- **74138:** 3 → 8, saídas **ativas em nível baixo**, com três entradas de habilitação.
- **7442:** BCD → decimal (10 saídas), também ativas em nível baixo.
- **BCD → 7 segmentos:** uma equação para cada segmento. Sem simplificar, elas ficam **muito grandes**.

---

## 📚 Para saber mais

Leituras recomendadas (procure **decodificadores** e **display de 7 segmentos**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.
- TEXAS INSTRUMENTS. **SNx4HC138 3-Line to 8-Line Decoders/Demultiplexers** (folha de dados SCLS107). Disponível em: <https://www.ti.com/lit/gpn/SN74HC138>.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.9](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-9-codigos) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.11 — Mapas de Karnaugh (1) →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-11-karnaugh-construcao)
