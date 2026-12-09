---
layout: default
title: "2.11 — Mapas de Karnaugh (1): construção e transferência"
---

# 2.11 — Mapas de Karnaugh (1): construção e transferência

> ⏱️ **Tempo estimado:** 30 a 40 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. A ideia do mapa → 3. Mapa de 2 variáveis → 4. Mapas de 3 e 4 variáveis → 5. A ordem 00, 01, 11, 10 → 6. Transferindo a tabela → 7. Vídeo → 8. Pratique → 9. Exercícios → 10. Resumo

> 📌 Os Mapas de Karnaugh são estudados em **três etapas**, uma por aula:
> **2.11 — construir o mapa e transferir a tabela** · 2.12 — agrupar · 2.13 — escrever a equação.

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- **desenhar** os mapas de 2, 3 e 4 variáveis;
- explicar por que as colunas seguem a ordem **00, 01, 11, 10**;
- **transferir** os valores de uma tabela verdade para o mapa.

---

## 💡 Conceito

### A ideia do mapa

O **Mapa de Karnaugh** (MK) é a **tabela verdade desenhada de outro jeito**: em vez de uma lista, uma **grade**.

Cada **célula** da grade é **uma linha** da tabela verdade. Então:

| Variáveis | Linhas da tabela | Células do mapa |
|:-:|:-:|:-:|
| 2 | 4 | 4 |
| 3 | 8 | 8 |
| 4 | 16 | 16 |

A vantagem: no mapa, os termos que podem ser simplificados ficam **um ao lado do outro**. A simplificação vira uma tarefa **visual**.

### Mapa de 2 variáveis

A variável **A** fica nas linhas e **B** nas colunas:

| A \ B | 0 | 1 |
|:-:|:-:|:-:|
| **0** | célula 0 | célula 1 |
| **1** | célula 2 | célula 3 |

### Mapas de 3 e 4 variáveis

- **3 variáveis:** A nas linhas; **BC** nas colunas.
- **4 variáveis:** **AB** nas linhas; **CD** nas colunas.

![Mapas de 3 e 4 variáveis com as células numeradas. As colunas e as linhas de dois bits seguem a ordem 00, 01, 11, 10](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/mk-estrutura.svg)

> 📌 **Outra forma de desenhar:** o mapa de 3 variáveis também pode ter **AB nas linhas** e **C nas colunas** (o mapa fica "em pé", com 4 linhas e 2 colunas). É assim no vídeo da parte II. O resultado é o mesmo, desde que as variáveis de 2 bits sigam a ordem 00, 01, 11, 10.

### A ordem 00, 01, 11, 10

Repare: as colunas **não** seguem a contagem binária (00, 01, **10**, **11**). Elas seguem **00, 01, 11, 10** — o **código Gray** da aula 2.9.

> 🔑 **Regra de ouro do mapa:** de uma célula para a **vizinha**, só **uma** variável muda.

Isso vale também nas **bordas**: a última coluna (10) e a primeira (00) diferem em **um bit só**. Por isso, no mapa, **a borda da direita "encosta" na da esquerda**, e a de baixo encosta na de cima (no mapa de 4 variáveis). É como se o mapa fosse enrolado num cilindro.

Como a ordem não é a da contagem, os números das células ficam "trocados": na primeira linha do mapa de 3 variáveis eles aparecem como **0, 1, 3, 2**.

### Transferindo a tabela para o mapa

Para cada linha da tabela verdade:

1. leia os valores das variáveis (por exemplo, A = 1, B = 0, C = 1);
2. encontre a célula na **linha A = 1** e na **coluna BC = 01**;
3. escreva nela o valor de **S**.

Ou, mais rápido: use o **número da linha** (a linha 5 vai para a célula 5).

---

## ✏️ Exemplo resolvido

Transfira para o mapa a tabela da **bomba com três sensores** (aula 2.5): S = 1 nas linhas 3, 5, 6 e 7.

| A \ BC | 00 | 01 | 11 | 10 |
|:-:|:-:|:-:|:-:|:-:|
| **0** | 0 | 0 | **1** (3) | 0 |
| **1** | 0 | **1** (5) | **1** (7) | **1** (6) |

Confira a linha 6: A = 1, B = 1, C = 0 → linha A = 1, coluna BC = 10 → última coluna. ✔️

---

## 🎬 Vídeo

🎬 Lógica combinatória: mapas de Karnaugh (parte I) — o vídeo tem 42 min. Para esta aula, assista a estes trechos:

- [01:23 — adjacência e laços: as duas ideias básicas](https://youtu.be/9utSVAJsyQs?t=83) (até 03:47)
- [06:35 — mapa de 2 variáveis](https://youtu.be/9utSVAJsyQs?t=395)
- [22:39 — mapa de 3 variáveis: por que a ordem das colunas importa](https://youtu.be/9utSVAJsyQs?t=1359)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

Abra o [🧰 Treinador de Mapas de Karnaugh](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/treinador-karnaugh.html) na etapa **① Tabela → mapa**:

1. Passe o mouse sobre as linhas da tabela e veja qual célula do mapa acende.
2. Antes de clicar em **Transferir**, tente prever o mapa no caderno. Depois confira.
3. Mude para 4 variáveis, clique em 🎲 **Sortear exercício** e repita.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quantas células tem um mapa de 4 variáveis?

**2.** Desenhe um mapa de 3 variáveis vazio, com os rótulos das linhas e colunas e o número de cada célula.

🟡 **Aplicando**

**3.** Transfira para o mapa a tabela de S = A + B·C (faça primeiro a tabela verdade).

**4.** Num mapa de 4 variáveis, em que célula fica a linha A = 1, B = 1, C = 0, D = 1? Qual é o número dela?

🔴 **Desafio**

**5.** Explique, com suas palavras, por que a coluna 10 é "vizinha" da coluna 00.

**6.** O que aconteceria se as colunas fossem colocadas na ordem 00, 01, 10, 11? Que vizinhança seria perdida?

---

## 📌 Resumo

- Cada **célula** do mapa = uma **linha** da tabela verdade.
- 3 variáveis: A × BC. 4 variáveis: AB × CD.
- Ordem **00, 01, 11, 10** (código Gray): entre vizinhas, só **uma** variável muda.
- As **bordas se continuam**: a direita encosta na esquerda; a de baixo, na de cima.

---

## 📚 Para saber mais

Leituras recomendadas (procure **diagramas de Veitch-Karnaugh** ou **Mapas de Karnaugh**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.10](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-10-decodificadores) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.12 — Mapas de Karnaugh (2) →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-12-karnaugh-agrupamentos)
