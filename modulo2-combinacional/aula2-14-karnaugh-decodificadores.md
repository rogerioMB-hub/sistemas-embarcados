---
layout: default
title: "2.14 — Karnaugh nos decodificadores"
---

# 2.14 — Karnaugh nos decodificadores

> ⏱️ **Tempo estimado:** 40 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Voltando ao display → 3. O "tanto faz" (X) → 4. Simplificando o segmento a → 5. Comparação → 6. Pratique → 7. Exercícios → 8. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- usar **condições "tanto faz"** (X) num Mapa de Karnaugh;
- simplificar a equação de um segmento do decodificador **BCD → 7 segmentos**;
- avaliar quanto o circuito ficou **menor**.

---

## 💡 Conceito

### Voltando ao display

Na aula 2.10, a equação do **segmento a**, sem simplificar, tinha **8 termos de 4 variáveis**. Vamos simplificá-la com o mapa.

### O "tanto faz" (X)

As entradas do decodificador são **BCD**. Os códigos de **1010 a 1111** (10 a 15) **nunca** chegam ao circuito (aula 2.9).

Então, para essas linhas, **tanto faz** se a saída é 0 ou 1. Marcamos com **X**.

> 🔑 No agrupamento, um **X** pode **entrar** num grupo, se isso deixar o grupo **maior**. Se não ajudar, ele fica de fora. Um X **nunca** é obrigatório.

### Simplificando o segmento a

Segmento a: **1** nos dígitos 0, 2, 3, 5, 6, 7, 8, 9 · **0** nos dígitos 1 e 4 · **X** de 10 a 15.

| AB \ CD | 00 | 01 | 11 | 10 |
|:-:|:-:|:-:|:-:|:-:|
| **00** | 1 (0) | 0 (1) | 1 (3) | 1 (2) |
| **01** | 0 (4) | 1 (5) | 1 (7) | 1 (6) |
| **11** | X (12) | X (13) | X (15) | X (14) |
| **10** | 1 (8) | 1 (9) | X (11) | X (10) |

Grupos (usando os X para crescer):

| Grupo | Células | O que fica | Termo |
|---|---|---|---|
| 1 | as duas últimas linhas inteiras (8, 9, 10, 11, 12, 13, 14, 15) | A = 1 | **A** |
| 2 | as duas últimas colunas inteiras (2, 3, 6, 7, 10, 11, 14, 15) | C = 1 | **C** |
| 3 | centro (5, 7, 13, 15) | B = 1, D = 1 | **B·D** |
| 4 | quatro cantos (0, 2, 8, 10) | B = 0, D = 0 | **<span class="ov">B</span>·<span class="ov">D</span>** |

**a = A + C + B·D + <span class="ov">B</span>·<span class="ov">D</span>**

### Comparação

| | Sem simplificar (aula 2.10) | Com Karnaugh |
|---|---|---|
| Termos | 8 | 4 |
| Variáveis por termo | 4 | 1 ou 2 |
| Portas E | 8 (de 4 entradas) | 2 (de 2 entradas) |

> 💡 Sem os X, os grupos 1 e 2 não poderiam ser oitavas. O "tanto faz" foi decisivo!

---

## 🎬 Vídeos de revisão

- 🎬 [Mapas de Karnaugh (parte I)](https://youtu.be/9utSVAJsyQs) — 42 min
- 🎬 Códigos (parte II) — trechos desta aula:
  - [02:22 — equações dos segmentos com Mapas de Karnaugh](https://youtu.be/W1AtIoAacjA?t=142) (até 06:42)
  - [07:00 — conversor para Excesso-3 usando X ("don't care")](https://youtu.be/W1AtIoAacjA?t=420) (até 11:45)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Treinador de Mapas de Karnaugh](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/treinador-karnaugh.html):

1. Escolha **4 variáveis**.
2. Na coluna S, marque **1** nas linhas 0, 2, 3, 5, 6, 7, 8, 9 e **X** nas linhas 10 a 15 (clique duas vezes para chegar ao X).
3. Monte os quatro grupos e veja se o treinador confirma a solução mínima.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Por que as linhas 10 a 15 recebem X no decodificador BCD → 7 segmentos?

**2.** Um X é obrigatório num grupo? Explique.

🟡 **Aplicando**

**3.** Simplifique o **segmento b** (1 nos dígitos 0, 1, 2, 3, 4, 7, 8, 9).

**4.** Simplifique o **segmento c** (1 em todos os dígitos, menos o 2).

🔴 **Desafio**

**5.** Simplifique os segmentos **d**, **e**, **f** e **g**.

**6.** Monte um **conversor BCD → Excesso-3**: 4 entradas, 4 saídas, X nas linhas 10 a 15. Simplifique cada saída com o mapa. (O vídeo resolve este exercício a partir de 07:00 — tente antes de assistir!)

**7.** Some o número de portas dos 7 segmentos antes e depois de simplificar. Quanto o circuito diminuiu?

> ✅ Para conferir: **b = <span class="ov">B</span> + <span class="ov">C</span>·<span class="ov">D</span> + C·D** e **c = B + <span class="ov">C</span> + D**. Os outros segmentos, confira no treinador.

---

## 📌 Resumo

- **X ("tanto faz"):** linhas que nunca acontecem. Podem entrar num grupo se ajudarem.
- O segmento a passou de **8 termos de 4 variáveis** para **a = A + C + B·D + <span class="ov">B</span>·<span class="ov">D</span>**.
- Mapas de Karnaugh + condições X = circuitos **muito menores**.

**Fim do Módulo 2.** No Módulo 3, os circuitos vão ganhar **memória**.

---

## 📚 Para saber mais

Leituras recomendadas (procure **condições irrelevantes / "don't care"** e **decodificador para display de 7 segmentos**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.13](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-13-karnaugh-equacao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/)
