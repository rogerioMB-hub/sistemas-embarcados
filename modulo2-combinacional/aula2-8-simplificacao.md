---
layout: default
title: "2.8 — Simplificação de circuitos"
---

# 2.8 — Simplificação de circuitos

> ⏱️ **Tempo estimado:** 40 a 50 minutos (pode ser dividida em duas sessões: identidades / simplificação da bomba)
>
> 📋 **Roteiro:** 1. Objetivos → 2. Por que simplificar → 3. Quem reduz e quem organiza → 4. O que são as identidades auxiliares → 5. Simplificando a bomba da aula 2.5 → 6. Vídeo → 7. Pratique → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar o papel dos **postulados** e das **propriedades** na simplificação;
- mostrar que as **identidades auxiliares** são atalhos feitos de propriedades e postulados;
- simplificar uma equação e **conferir** o resultado com a tabela verdade.

---

## 💡 Conceito

### Por que simplificar

Uma equação menor significa um circuito com **menos portas**: mais barato, menor, com menos ligações para errar e mais fácil de testar.

### Quem reduz e quem organiza

| | Papel | Exemplo |
|---|---|---|
| **Postulados** (aula 2.6) | **reduzem**: trocam por algo menor | B + <span class="ov">B</span> = 1 · A·1 = A |
| **Propriedades** (aula 2.7) | **organizam**: aproximam termos para um postulado agir | A·B + A·<span class="ov">B</span> = A·(B + <span class="ov">B</span>) |

> 📌 Simplificar é alternar: **organizar** com uma propriedade, **reduzir** com um postulado, e repetir.

**Exemplo curto:** S = A·B + A·<span class="ov">B</span>

| Passo | Expressão | O que foi feito |
|---|---|---|
| 1 | A·(B + <span class="ov">B</span>) | **organizar**: A em evidência (distributiva) |
| 2 | A·1 | **reduzir**: B + <span class="ov">B</span> = 1 (postulado) |
| 3 | **A** | **reduzir**: A·1 = A (postulado) |

### O que são, de fato, as identidades auxiliares

As identidades da aula 2.7 **não são regras novas**. Cada uma é uma sequência de propriedades e postulados que aparece tanto que ganhou nome. São **atalhos**.

**A + A·B = A**

| Passo | Expressão | O que foi feito |
|---|---|---|
| 1 | A·1 + A·B | A = A·1 (postulado, usado ao contrário) |
| 2 | A·(1 + B) | A em evidência (propriedade) |
| 3 | A·1 | 1 + B = 1 (postulado) |
| 4 | **A** | A·1 = A (postulado) |

**A + <span class="ov">A</span>·B = A + B**

| Passo | Expressão | O que foi feito |
|---|---|---|
| 1 | A + A·B + <span class="ov">A</span>·B | A = A + A·B (a identidade que acabamos de provar) |
| 2 | A + B·(A + <span class="ov">A</span>) | B em evidência (propriedade) |
| 3 | A + B·1 | A + <span class="ov">A</span> = 1 (postulado) |
| 4 | **A + B** | B·1 = B (postulado) |

**(A + B)·(A + C) = A + B·C**

| Passo | Expressão | O que foi feito |
|---|---|---|
| 1 | A·A + A·C + B·A + B·C | distributiva (propriedade) |
| 2 | A + A·C + A·B + B·C | A·A = A (postulado) e comutativa |
| 3 | A·(1 + C + B) + B·C | A em evidência (propriedade) |
| 4 | A·1 + B·C | 1 + ... = 1 (postulado) |
| 5 | **A + B·C** | A·1 = A (postulado) |

Quem **reduziu** em todas elas foram os **postulados**. As propriedades só prepararam o caminho.

---

## ✏️ Exemplo resolvido — a bomba da aula 2.5

Na aula 2.5 chegamos a:

S = <span class="ov">A</span>·B·C + A·<span class="ov">B</span>·C + A·B·<span class="ov">C</span> + A·B·C

O termo **A·B·C** "combina" com os outros três. Como **X + X = X** (postulado), podemos escrevê-lo **três vezes** sem mudar nada:

S = <span class="ov">A</span>·B·C + **A·B·C** + A·<span class="ov">B</span>·C + **A·B·C** + A·B·<span class="ov">C</span> + **A·B·C**

Agora juntamos em pares:

| Par | Organizar (evidência) | Reduzir |
|---|---|---|
| <span class="ov">A</span>·B·C + A·B·C | B·C·(<span class="ov">A</span> + A) | B·C·1 = **B·C** |
| A·<span class="ov">B</span>·C + A·B·C | A·C·(<span class="ov">B</span> + B) | A·C·1 = **A·C** |
| A·B·<span class="ov">C</span> + A·B·C | A·B·(<span class="ov">C</span> + C) | A·B·1 = **A·B** |

**Resultado: S = A·B + A·C + B·C**

Leitura: "a bomba liga quando **A e B**, ou **A e C**, ou **B e C** estão em 1" — exatamente "pelo menos dois sensores"!

![Circuito simplificado da bomba: três portas E de duas entradas (A·B, A·C e B·C) ligadas a uma porta OU de três entradas, sem inversores](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/bomba-simplificada.svg)

| | Antes | Depois |
|---|---|---|
| Termos | 4 termos de 3 variáveis | 3 termos de 2 variáveis |
| Portas E | 4 portas de 3 entradas | 3 portas de 2 entradas |
| Inversores | 3 | **nenhum** |

> 💡 Repetir o A·B·C foi um "truque" que exige prática para enxergar. Os **Mapas de Karnaugh** (aulas 2.11 a 2.14) mostram esses pares de forma **visual**, sem truques.

---

## 🎬 Vídeo

🎬 [Teoremas da álgebra booleana — 13:46: manipulação algébrica passo a passo](https://youtu.be/8mZhkvgO23w?t=826) (até o fim)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

**Sempre confira uma simplificação.** No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), digite a equação **antes** e **depois** de simplificar. As colunas S devem ser **iguais**.

- `A'.B.C + A.B'.C + A.B.C' + A.B.C` e `A.B + A.C + B.C`
- `A.B + A.B'` e `A`

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Diga se cada passo **organiza** ou **reduz**: **a)** A·B + A·C = A·(B + C) **b)** C + <span class="ov">C</span> = 1 **c)** A·B = B·A

**2.** Simplifique: **a)** S = X·Y + X·<span class="ov">Y</span> **b)** S = A + A·B

🟡 **Aplicando**

**3.** Simplifique e confira no gerador: **a)** S = <span class="ov">A</span>·B + A·B **b)** S = A·B·C + A·B·<span class="ov">C</span> **c)** S = A + <span class="ov">A</span>·C

**4.** Simplifique a soma de produtos que você obteve no exercício 3 da aula 2.5 (portão automático).

🔴 **Desafio**

**5.** Simplifique S = <span class="ov">A</span>·<span class="ov">B</span> + <span class="ov">A</span>·B + A·<span class="ov">B</span>. (Dica: repita um termo, como no exemplo da bomba.)

**6.** Mostre, passo a passo, que A·(<span class="ov">A</span> + B) = A·B. Indique em cada passo se você organizou ou reduziu.

---

## 📌 Resumo

- **Postulados reduzem; propriedades organizam.** Simplificar é alternar os dois.
- As **identidades auxiliares** são **atalhos**: sequências prontas de propriedades e postulados.
- Repetir um termo (X = X + X) às vezes ajuda a formar pares.
- **Sempre confira** o resultado com a tabela verdade.

---

## 📚 Para saber mais

Leituras recomendadas (procure **simplificação de expressões booleanas**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.7](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-7-propriedades-e-identidades) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.9 — Códigos →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-9-codigos)
