---
layout: default
title: "2.7 — Propriedades, De Morgan e identidades auxiliares"
---

# 2.7 — Propriedades, De Morgan e identidades auxiliares

> ⏱️ **Tempo estimado:** 40 minutos (pode ser dividida em duas sessões: propriedades / De Morgan e identidades)
>
> 📋 **Roteiro:** 1. Objetivos → 2. Propriedades → 3. Teoremas de De Morgan → 4. Identidades auxiliares → 5. Vídeos → 6. Pratique → 7. Exercícios → 8. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- aplicar as propriedades **comutativa**, **associativa** e **distributiva**;
- aplicar os dois **teoremas de De Morgan**;
- reconhecer as três **identidades auxiliares**.

---

## 💡 Conceito

### Propriedades: as regras que organizam

Na aula 2.6, os **postulados reduziam** a expressão. As **propriedades** fazem outro trabalho:

> As **propriedades organizam**: mudam a **ordem** ou o **agrupamento** dos termos, sem diminuir a expressão. Elas preparam o terreno para um postulado reduzir.

| Propriedade | Na adição (OU) | Na multiplicação (E) |
|---|---|---|
| **Comutativa** (a ordem não importa) | A + B = B + A | A·B = B·A |
| **Associativa** (o agrupamento não importa) | (A + B) + C = A + (B + C) | (A·B)·C = A·(B·C) |
| **Distributiva** | A·(B + C) = A·B + A·C | |

A distributiva também funciona "de trás para frente", colocando um termo **em evidência**:

A·B + A·C = A·(B + C)

> 💡 Colocar em evidência é a jogada mais usada na simplificação. Ela aproxima termos para que um postulado (como B + <span class="ov">B</span> = 1) possa agir.

### Teoremas de De Morgan

São os teoremas que dizem como "quebrar" uma barra que cobre um grupo:

| Teorema | Equação | Em palavras |
|---|---|---|
| 1º | <span class="ov">A · B</span> = <span class="ov">A</span> + <span class="ov">B</span> | a barra sobre um **E** vira um **OU** de barras |
| 2º | <span class="ov">A + B</span> = <span class="ov">A</span> · <span class="ov">B</span> | a barra sobre um **OU** vira um **E** de barras |

**Receita:** ao "quebrar" a barra, **troque o sinal** (· vira +, + vira ·) e **barre cada variável**.

![Teoremas de De Morgan em símbolos: porta E com bolinha na saída equivale a porta OU com bolinhas nas entradas; porta OU com bolinha na saída equivale a porta E com bolinhas nas entradas](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/de-morgan.svg)

**Prova do 1º teorema pela tabela verdade:**

| A | B | A·B | <span class="ov">A·B</span> | <span class="ov">A</span> | <span class="ov">B</span> | <span class="ov">A</span> + <span class="ov">B</span> |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | **1** | 1 | 1 | **1** |
| 0 | 1 | 0 | **1** | 1 | 0 | **1** |
| 1 | 0 | 0 | **1** | 0 | 1 | **1** |
| 1 | 1 | 1 | **0** | 0 | 0 | **0** |

As colunas em negrito são iguais. ✔️

### Identidades auxiliares

São três igualdades que aparecem **muitas vezes** na simplificação. Vale a pena reconhecê-las:

| Identidade | Nome usado neste curso |
|---|---|
| A + A·B = A | absorção |
| A + <span class="ov">A</span>·B = A + B | absorção com barra |
| (A + B)·(A + C) = A + B·C | distributiva da adição |

Na **aula 2.8** vamos ver de onde elas vêm — e descobrir que não são regras novas.

---

## 🎬 Vídeos

- 🎬 Teoremas da álgebra booleana — trechos desta aula:
  - [8:24 — propriedades comutativa, associativa e distributiva](https://youtu.be/8mZhkvgO23w?t=504) (até 12:50)
  - [13:46 — provando igualdades passo a passo (identidades)](https://youtu.be/8mZhkvgO23w?t=826)
- 🎬 [Lógica combinatória: os teoremas de Morgan](https://youtu.be/VQXLuodRhg8) — 12 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Aplique De Morgan em S = <span class="ov">A + B·C</span>.

1. A barra cobre um **OU** (A **+** B·C). Pelo 2º teorema: S = <span class="ov">A</span> · <span class="ov">B·C</span>
2. Ainda há uma barra sobre um **E** (B·C). Pelo 1º teorema: <span class="ov">B·C</span> = <span class="ov">B</span> + <span class="ov">C</span>
3. Resultado: **S = <span class="ov">A</span>·(<span class="ov">B</span> + <span class="ov">C</span>)**

> ⚠️ Os parênteses em (<span class="ov">B</span> + <span class="ov">C</span>) são necessários: eles mantêm o OU junto, como estava sob a barra.

---

## 🧰 Pratique

No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), confira cada resultado comparando as colunas S:

- `(A.B)'` e `A'+B'`
- `(A+B)'` e `A'.B'`
- `(A+B.C)'` e `A'.(B'+C')`
- `A+A'.B` e `A+B`

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Aplique De Morgan: **a)** <span class="ov">X·Y</span> **b)** <span class="ov">X + Y</span>

**2.** Coloque em evidência: **a)** A·B + A·C **b)** A·<span class="ov">B</span> + A·B

🟡 **Aplicando**

**3.** Prove o 2º teorema de De Morgan com a tabela verdade.

**4.** Aplique De Morgan até não restar barra sobre grupos: **a)** <span class="ov">A·B·C</span> **b)** <span class="ov">A·B + C</span>

🔴 **Desafio**

**5.** Prove a identidade A + A·B = A com a tabela verdade.

**6.** Mostre que uma porta E com uma bolinha em **cada** entrada e uma na saída se comporta como uma porta OU. (Dica: use De Morgan e o postulado <span class="ov"><span class="ov">A</span></span> = A.)

---

## 📌 Resumo

- **Propriedades organizam:** comutativa, associativa, distributiva (e colocar em evidência).
- **De Morgan:** ao quebrar a barra, **troque o sinal** e **barre cada variável**.
- **Identidades auxiliares:** A + A·B = A · A + <span class="ov">A</span>·B = A + B · (A + B)·(A + C) = A + B·C.

---

## 📚 Para saber mais

Leituras recomendadas (procure **álgebra de Boole — propriedades, teoremas de De Morgan e identidades auxiliares**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.6](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-6-postulados) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.8 — Simplificação →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-8-simplificacao)
