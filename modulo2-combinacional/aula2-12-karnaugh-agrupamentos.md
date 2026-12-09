---
layout: default
title: "2.12 — Mapas de Karnaugh (2): agrupamentos"
---

# 2.12 — Mapas de Karnaugh (2): agrupamentos

> ⏱️ **Tempo estimado:** 35 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Por que agrupar → 3. As regras → 4. As bordas → 5. Estratégia → 6. Vídeo → 7. Pratique → 8. Exercícios → 9. Resumo

> 📌 Etapas dos Mapas de Karnaugh: 2.11 — construir e transferir · **2.12 — agrupar** · 2.13 — escrever a equação.

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- aplicar as **regras** de agrupamento;
- usar as **bordas** do mapa (continuidade);
- escolher grupos **grandes** e **poucos**.

---

## 💡 Conceito

### Por que agrupar

Lembra da aula 2.8? Dois termos que diferem em **uma variável só** se juntam e essa variável **some**:

A·B·C + A·B·<span class="ov">C</span> = A·B·(C + <span class="ov">C</span>) = A·B

No mapa, termos assim estão em **células vizinhas**. **Agrupar** células vizinhas é fazer essa simplificação **sem contas**.

> 📖 Nos vídeos, o grupo também é chamado de **laço**.

### As regras

1. Agrupe **somente células com 1**. (Células com X — "tanto faz" — podem entrar se ajudarem.)
2. Cada grupo tem **1, 2, 4, 8 ou 16** células (potências de 2). **Nunca 3, 5, 6...**
3. O grupo tem forma de **retângulo** (ou quadrado). Nada de "L" nem diagonal.
4. **Todo 1** precisa estar em **pelo menos um** grupo.
5. Um 1 **pode** estar em mais de um grupo, se isso deixar os grupos maiores. (Nos vídeos, isso é chamado de **"empréstimo"**: um grupo "pega emprestado" um 1 que já está em outro.)

### As bordas

Como vimos na aula 2.11, as bordas se continuam. Então valem grupos que "atravessam" a borda:

![Três mapas de 4 variáveis: um par vertical nas células 5 e 13; uma quadra que usa as bordas esquerda e direita, células 4, 6, 12 e 14; e a quadra dos quatro cantos, células 0, 2, 8 e 10](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/mk-agrupamentos.svg)

- **Bordas laterais:** a coluna 00 e a coluna 10 são vizinhas (quadra do meio).
- **Quatro cantos:** no mapa de 4 variáveis, os quatro cantos formam **uma quadra** (último mapa).

### Estratégia: grande e poucos

- Grupo **maior** → termo **menor** (mais variáveis somem).
  - par (2 células) → some **1** variável;
  - quadra (4) → somem **2**;
  - oitava (8) → somem **3**.
- **Menos** grupos → **menos** termos na equação.

**Ordem prática:**

1. Procure primeiro os 1 que **só podem** ser agrupados de um jeito.
2. Faça os maiores grupos possíveis com eles.
3. Cubra os 1 que sobraram, sempre com o maior grupo possível.

---

## ✏️ Exemplo resolvido

Agrupe o mapa da **bomba** (aula 2.11):

| A \ BC | 00 | 01 | 11 | 10 |
|:-:|:-:|:-:|:-:|:-:|
| **0** | 0 | 0 | 1 (3) | 0 |
| **1** | 0 | 1 (5) | 1 (7) | 1 (6) |

- A célula **3** só tem um vizinho com 1: a **7**. → grupo **{3, 7}**.
- A célula **5** só pode se juntar à **7**. → grupo **{5, 7}**.
- A célula **6** só pode se juntar à **7**. → grupo **{6, 7}**.

Três **pares**, todos usando a célula 7 (pode repetir!). Na aula 2.13 vamos transformar cada par num termo.

> ⚠️ Um grupo {5, 7, 6} **não vale**: tem 3 células.

---

## 🎬 Vídeo

🎬 Lógica combinatória: mapas de Karnaugh (parte I) — trechos desta aula:

- [06:59 — agrupamentos (laços): buscar o maior grupo possível](https://youtu.be/9utSVAJsyQs?t=419)
- [31:48 — mapa de 4 variáveis: bordas conectadas e quartetos](https://youtu.be/9utSVAJsyQs?t=1908)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Treinador de Mapas de Karnaugh](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/treinador-karnaugh.html), etapa **② Agrupar**:

1. Clique nas células 3 e 7. O treinador diz se o grupo é válido e mostra **qual variável muda**.
2. Tente formar um grupo inválido (por exemplo, 3 células) e leia a mensagem.
3. Sorteie exercícios de 4 variáveis e procure grupos **pelas bordas**.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quais tamanhos de grupo são permitidos?

**2.** Num mapa de 3 variáveis, as células 4 e 6 podem formar um par? Por quê?

🟡 **Aplicando**

**3.** Num mapa de 4 variáveis, todas as células da primeira coluna (0, 4, 12, 8) valem 1. Que grupo você faria?

**4.** Agrupe o mapa de 3 variáveis com S = 1 nas células 0, 2, 4 e 6.

🔴 **Desafio**

**5.** Num mapa de 4 variáveis, S = 1 nas células 0, 2, 8, 10 e 5. Quantos grupos são necessários? Desenhe-os.

**6.** Por que é melhor fazer **uma quadra** do que **dois pares** cobrindo as mesmas 4 células?

---

## 📌 Resumo

- Agrupe **só 1** (e X, se ajudar), em grupos de **1, 2, 4, 8 ou 16**, em forma de **retângulo**.
- As **bordas** se continuam, inclusive os **quatro cantos**.
- Grupos **grandes** e **poucos**. Um 1 pode estar em mais de um grupo.

---

## 📚 Para saber mais

Leituras recomendadas (procure **Mapas de Karnaugh — agrupamentos**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.11](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-11-karnaugh-construcao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.13 — Mapas de Karnaugh (3) →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-13-karnaugh-equacao)
