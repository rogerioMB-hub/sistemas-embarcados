---
layout: default
title: "2.2 — Portas lógicas E, OU e NÃO"
---

# 2.2 — Portas lógicas E, OU e NÃO

> ⏱️ **Tempo estimado:** 30 a 40 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Porta E → 3. Porta OU → 4. Porta NÃO → 5. NÃO-E e NÃO-OU → 6. Vídeo → 7. Exemplo resolvido → 8. Pratique no simulador → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- reconhecer o **símbolo** das portas E, OU e NÃO;
- montar e ler a **tabela verdade** de cada uma;
- relacionar cada porta com um **circuito de chaves e lâmpada**;
- escrever a **equação** de cada porta usando `·`, `+` e a barra;
- montar as portas **NÃO-E** e **NÃO-OU** combinando portas.

---

## 💡 Conceito

Uma **porta lógica** é um circuito que recebe sinais de entrada (0 ou 1) e produz uma saída (0 ou 1), sempre seguindo a mesma regra.

Nesta aula usamos uma convenção simples:

| Elemento | Vale **0** | Vale **1** |
|---|---|---|
| Chave | aberta | fechada |
| Lâmpada (saída **S**) | apagada | acesa |

As três portas básicas são **E**, **OU** e **NÃO**. Todos os outros circuitos combinacionais são construídos a partir delas.

![Símbolos das portas E, OU e NÃO, com as equações S = A·B, S = A + B e S = A barrado](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/portas-simbolos.svg)

### Porta E (AND)

**Regra:** a saída é 1 **somente** quando **todas** as entradas são 1.

**Circuito elétrico:** as chaves ficam **em série**. A corrente só passa se A **e** B estiverem fechadas.

| A | B | S = A·B |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | **1** |

**Equação:** `S = A·B` — lê-se "S é igual a A **E** B".
O ponto (·) é o operador **E**. Basta um 0 nas entradas para a saída ser 0.

### Porta OU (OR)

**Regra:** a saída é 1 quando **pelo menos uma** entrada é 1.

**Circuito elétrico:** as chaves ficam **em paralelo**. Basta uma delas fechada para a corrente passar.

| A | B | S = A + B |
|:-:|:-:|:-:|
| 0 | 0 | **0** |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 1 |

**Equação:** `S = A + B` — lê-se "S é igual a A **OU** B".

> ⚠️ Atenção: aqui o `+` **não é soma**. Na linha A = 1, B = 1, o resultado é **1**, e não 2. Em lógica só existem 0 e 1.

### Porta NÃO (NOT) — o inversor

**Regra:** a saída é sempre o **contrário** da entrada. Ela tem **uma entrada só**.

**Circuito elétrico:** a chave fica **em paralelo com a lâmpada**. Quando a chave fecha, a corrente passa por ela (caminho mais fácil) e a lâmpada apaga. O resistor limita a corrente nesse momento.

| A | S = <span class="ov">A</span> |
|:-:|:-:|
| 0 | 1 |
| 1 | 0 |

**Equação:** S = <span class="ov">A</span> — lê-se "S é igual a A **barrado**" ou "NÃO A".
A **barra** sobre a letra indica a inversão. No símbolo, quem indica a inversão é a **bolinha** na saída.

![Circuitos elétricos equivalentes: chaves em série para a porta E, chaves em paralelo para a porta OU e chave em paralelo com a lâmpada para a porta NÃO](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/portas-equivalente-eletrico.svg)

### Combinando portas: NÃO-E (NAND) e NÃO-OU (NOR)

Se ligarmos uma porta **NÃO** na saída de uma porta **E**, a saída fica **invertida**. Essa combinação é tão usada que virou uma porta com nome próprio: **NÃO-E** (em inglês, **NAND**). O mesmo vale para **OU + NÃO** = **NÃO-OU** (**NOR**).

No símbolo, basta colocar a **bolinha** de inversão na saída.

![Uma porta E seguida de uma porta NÃO equivale à porta NÃO-E (E com bolinha na saída), S = A·B barrado; uma porta OU seguida de uma porta NÃO equivale à porta NÃO-OU (OU com bolinha na saída), S = A + B barrado](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/nand-nor.svg)

| A | B | A·B | **NÃO-E**: S = <span class="ov">A·B</span> | A + B | **NÃO-OU**: S = <span class="ov">A + B</span> |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | **1** | 0 | **1** |
| 0 | 1 | 0 | **1** | 1 | **0** |
| 1 | 0 | 0 | **1** | 1 | **0** |
| 1 | 1 | 1 | **0** | 1 | **0** |

Para obter a tabela, é só **inverter** a coluna da porta E (ou da porta OU).

> ⚠️ Repare: a barra cobre **o grupo todo** (A·B), e não cada letra. Na aula 2.7 vamos ver que <span class="ov">A·B</span> é diferente de <span class="ov">A</span>·<span class="ov">B</span>.

### Quatro formas de dizer a mesma coisa

Para cada porta você viu: **regra em palavras**, **circuito**, **tabela verdade** e **equação**. As quatro descrevem o mesmo comportamento. Ao longo do Módulo 2 vamos aprender a passar de uma forma para a outra.

---

## 🎬 Vídeo

🎬 [Lógica combinatória: portas lógicas E, OU e NÃO (simbologia, tabelas verdade e análogos elétricos)](https://youtu.be/1ju5MyIFjD4) — 16 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

**Situação:** uma prensa industrial só pode descer quando o operador aperta **dois botões ao mesmo tempo**, um com cada mão. Assim as mãos ficam longe da área de perigo.

**Passo 1 — Quem são as entradas e a saída?**
- A = botão da mão esquerda (1 = apertado)
- B = botão da mão direita (1 = apertado)
- S = prensa desce (1 = desce)

**Passo 2 — Qual é a regra?** A prensa desce **só** se A **e** B estiverem apertados.

**Passo 3 — Tabela verdade:**

| A | B | S |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 0 | 1 | 0 |
| 1 | 0 | 0 |
| 1 | 1 | 1 |

**Passo 4 — Reconhecer a porta:** é a tabela da porta **E**. Então `S = A·B`.

---

## 🧰 Pratique

Abra o [🧰 Simulador de portas lógicas](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/portas-logicas.html).

1. Escolha **Porta E**. Clique nas chaves e passe pelas **4 linhas** da tabela. Em qual linha a lâmpada acende?
2. Faça o mesmo com a **Porta OU**. Em quantas linhas a lâmpada acende?
3. Na **Porta NÃO**, feche a chave A. O que acontece com a lâmpada? Por quê?

Depois, no [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), digite `A.B`, depois `A+B`, depois `A'`, e compare com as tabelas desta aula. Para as portas NÃO-E e NÃO-OU, digite `(A.B)'` e `(A+B)'`.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Desenhe o símbolo das portas E, OU e NÃO e escreva a equação de cada uma.

**2.** Complete: na porta **E**, a saída é 1 quando ______. Na porta **OU**, a saída é 0 quando ______.

**3.** Quanto vale `1 + 1` na lógica booleana? Por que é diferente da matemática comum?

🟡 **Aplicando**

**4.** Monte a tabela verdade de uma porta **E de três entradas** (`S = A·B·C`). Quantas linhas ela tem? Em quantas a saída é 1?

**5.** Faça o mesmo para uma porta **OU de três entradas** (`S = A + B + C`).

**6.** Um alarme toca (S = 1) se o **sensor da janela** (J) **ou** o **sensor de presença** (P) for acionado. Que porta lógica representa esse alarme? Escreva a equação e a tabela verdade.

**7.** Monte a tabela verdade de uma porta **NÃO-E de três entradas**, S = <span class="ov">A·B·C</span>. Em quantas linhas a saída é 0?

🔴 **Desafio**

**8.** Uma máquina só liga se a **tampa de proteção estiver fechada** (T = 1) **e** o botão de partida for apertado (B = 1). Escreva a equação e a tabela verdade. Depois, desenhe o circuito com chaves e lâmpada.

**9.** Pense em uma situação do seu dia a dia que funcione como uma porta NÃO. Descreva a entrada, a saída e a tabela.

---

## 📌 Resumo

| Porta | Regra | Circuito | Equação |
|---|---|---|---|
| **E** | 1 só se **todas** forem 1 | chaves em **série** | S = A·B |
| **OU** | 1 se **pelo menos uma** for 1 | chaves em **paralelo** | S = A + B |
| **NÃO** | inverte a entrada | chave em paralelo com a carga | S = <span class="ov">A</span> |
| **NÃO-E** | E seguida de NÃO | — | S = <span class="ov">A·B</span> |
| **NÃO-OU** | OU seguida de NÃO | — | S = <span class="ov">A + B</span> |

- Na lógica, `+` significa **OU** e `·` significa **E**. Não são soma e multiplicação comuns.
- A **barra** (na equação) e a **bolinha** (no símbolo) indicam **inversão**.

---

## 📚 Para saber mais

Leituras recomendadas (procure o capítulo sobre **portas lógicas / funções lógicas**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.1 — O que é lógica combinatória](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-1-o-que-e-logica-combinatoria) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.3 — Da equação para a tabela verdade →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-3-equacao-para-tabela-verdade)
