---
layout: default
title: "2.13 — Mapas de Karnaugh (3): do grupo para a equação"
---

# 2.13 — Mapas de Karnaugh (3): do grupo para a equação

> ⏱️ **Tempo estimado:** 40 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Fica o que não muda → 3. Exemplo com 3 variáveis → 4. Exemplo com 4 variáveis → 5. Vídeo → 6. Pratique → 7. Exercícios → 8. Resumo

> 📌 Etapas dos Mapas de Karnaugh: 2.11 — construir e transferir · 2.12 — agrupar · **2.13 — escrever a equação**.

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- transformar **cada grupo** num termo E;
- montar a **equação simplificada** juntando os termos;
- conferir o resultado.

---

## 💡 Conceito

### Fica o que não muda

Para cada grupo, olhe os valores das variáveis em **todas** as células dele:

- a variável que **muda** dentro do grupo (vale 0 em umas células e 1 em outras) → **sai**;
- a variável que **não muda** → **fica** no termo:
  - se ela vale sempre **1**, entra **normal**;
  - se ela vale sempre **0**, entra **barrada**.

Depois, junte os termos de todos os grupos com **OU** (+).

> 🔑 Resumindo numa frase: **no grupo, fica o que não muda.**

Por que funciona? É exatamente o que fizemos na aula 2.8: a variável que muda aparece como X + <span class="ov">X</span> = 1 e desaparece.

---

## ✏️ Exemplo 1 — a bomba (3 variáveis)

Os três pares da aula 2.12:

**Grupo {3, 7}:**

| célula | A | B | C |
|:-:|:-:|:-:|:-:|
| 3 | 0 | 1 | 1 |
| 7 | 1 | 1 | 1 |
| | **muda** | fica (1) | fica (1) |

Termo: **B·C**

Fazendo o mesmo com os outros:

- **{5, 7}** → B muda; A = 1 e C = 1 ficam → **A·C**
- **{6, 7}** → C muda; A = 1 e B = 1 ficam → **A·B**

**S = A·B + A·C + B·C** — o mesmo resultado da aula 2.8, agora **sem contas** e sem o "truque" de repetir termos.

---

## ✏️ Exemplo 2 — quatro cantos (4 variáveis)

S = 1 nas células 0, 2, 8, 10 (cantos) e 5, 7, 13, 15 (centro).

| AB \ CD | 00 | 01 | 11 | 10 |
|:-:|:-:|:-:|:-:|:-:|
| **00** | 1 (0) | 0 | 0 | 1 (2) |
| **01** | 0 | 1 (5) | 1 (7) | 0 |
| **11** | 0 | 1 (13) | 1 (15) | 0 |
| **10** | 1 (8) | 0 | 0 | 1 (10) |

**Grupo dos cantos {0, 2, 8, 10}:**

| célula | A | B | C | D |
|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 |
| 2 | 0 | 0 | 1 | 0 |
| 8 | 1 | 0 | 0 | 0 |
| 10 | 1 | 0 | 1 | 0 |
| | muda | fica (0) | muda | fica (0) |

Termo: **<span class="ov">B</span>·<span class="ov">D</span>**

**Grupo do centro {5, 7, 13, 15}:** A e C mudam; B = 1 e D = 1 ficam → **B·D**

**S = <span class="ov">B</span>·<span class="ov">D</span> + B·D**

Sem o mapa, a soma de produtos teria **8 termos de 4 variáveis**. Agora são **2 termos de 2 variáveis**.

---

## 🎬 Vídeos

- 🎬 [Mapas de Karnaugh (parte I) — 07:04: extraindo a equação simplificada](https://youtu.be/9utSVAJsyQs?t=424)
- 🎬 Mapa de Karnaugh (parte II) — um exercício completo, do começo ao fim (9 min):
  - [0:24 — montagem do mapa](https://youtu.be/O8ci61EfWEI?t=24)
  - [1:43 — transferência dos valores](https://youtu.be/O8ci61EfWEI?t=103)
  - [3:22 — agrupamentos e "empréstimo"](https://youtu.be/O8ci61EfWEI?t=202)
  - [5:11 — extração da equação: fica o que não muda](https://youtu.be/O8ci61EfWEI?t=311)

> 📌 No vídeo da parte II, o mapa de 3 variáveis está desenhado com **AB nas linhas** e **C nas colunas** — o contrário do que usamos nestas aulas. **As duas formas funcionam**: o que importa é manter a ordem 00, 01, 11, 10. Veja a nota na aula 2.11.

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Treinador de Mapas de Karnaugh](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/treinador-karnaugh.html):

1. Monte os três pares da bomba na etapa **② Agrupar** e vá para **③ Equação**.
2. O treinador diz se sua equação está correta e se existe uma **menor**.
3. Sorteie 5 exercícios de 4 variáveis. Resolva no caderno antes de conferir.

**Confira também** a equação final no [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html): a tabela tem que ser igual à original.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Num grupo, A vale 1 em todas as células, B muda e C vale 0 em todas. Qual é o termo?

**2.** Num mapa de 3 variáveis, qual termo corresponde ao grupo {0, 2, 4, 6}?

🟡 **Aplicando**

**3.** Simplifique pelo mapa: S = 1 nas linhas 1, 3, 5 e 7 de uma tabela de 3 variáveis.

**4.** Simplifique a soma de produtos do portão automático (exercício 3 da aula 2.5). Compare com o resultado da aula 2.8.

🔴 **Desafio**

**5.** Simplifique pelo mapa (4 variáveis): S = 1 nas linhas 0, 1, 2, 3, 8, 9, 10 e 11.

**6.** Simplifique: S = <span class="ov">A</span>·<span class="ov">B</span>·<span class="ov">C</span>·<span class="ov">D</span> + <span class="ov">A</span>·<span class="ov">B</span>·C·<span class="ov">D</span> + A·<span class="ov">B</span>·<span class="ov">C</span>·<span class="ov">D</span> + A·<span class="ov">B</span>·C·<span class="ov">D</span> + A·B·C·D.

---

## 📌 Resumo

- **No grupo, fica o que não muda.** Variável em 1 → normal; em 0 → barrada; que muda → sai.
- Um termo por grupo; os termos se juntam com **OU**.
- Par: some 1 variável · quadra: somem 2 · oitava: somem 3.
- **Sempre confira** com a tabela verdade.

---

## 📚 Para saber mais

Leituras recomendadas (procure **Mapas de Karnaugh — simplificação**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.12](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-12-karnaugh-agrupamentos) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.14 — Karnaugh nos decodificadores →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-14-karnaugh-decodificadores)
