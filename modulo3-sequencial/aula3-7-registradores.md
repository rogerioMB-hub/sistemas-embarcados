---
layout: default
title: "3.7 — Registradores"
---

# 3.7 — Registradores

> ⏱️ **Tempo estimado:** 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Vários bits juntos → 3. Registrador paralelo → 4. Registrador de deslocamento → 5. Série e paralelo → 6. O 74HC595 → 7. Vídeos → 8. Pratique → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar o que é um **registrador**;
- diferenciar registrador **paralelo** e de **deslocamento**;
- acompanhar, passo a passo, um número **entrando bit a bit** num registrador de deslocamento.

---

## 💡 Conceito

### Vários bits juntos

Na aula 3.6, o flip-flop D guardava **1 bit**. Para guardar um número de 4 ou 8 bits, colocamos **4 ou 8 flip-flops D** lado a lado, com o **mesmo clock**. Isso é um **registrador**.

> 📌 Os **registradores** de um microcontrolador (Módulo 4) são exatamente isso: grupos de flip-flops que guardam números.

### Registrador paralelo

Cada flip-flop tem a **sua** entrada D. Na borda do clock, **todos os bits entram ao mesmo tempo**.

- Rápido: o número inteiro entra de uma vez.
- Precisa de **um fio por bit**.

### Registrador de deslocamento

Os flip-flops ficam **em fila**: o Q de um vai para o D do seguinte. Só o primeiro recebe a **entrada serial**.

![Quatro flip-flops D em fila com o mesmo clock: a entrada serial vai para o primeiro, e o Q de cada um vai para o D do seguinte; a cada borda, cada bit anda uma casa para a direita](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/registrador-deslocamento.svg)

A cada borda do clock, **cada bit anda uma casa** para a direita.

### Exemplo: enviando 1011 bit a bit

Registrador começa zerado. Enviamos o número **1011**, começando pelo bit da **direita** (o 1 de menor peso):

| Borda | Entrada | Q0 | Q1 | Q2 | Q3 |
|:-:|:-:|:-:|:-:|:-:|:-:|
| início | — | 0 | 0 | 0 | 0 |
| 1 | 1 | **1** | 0 | 0 | 0 |
| 2 | 1 | **1** | 1 | 0 | 0 |
| 3 | 0 | **0** | 1 | 1 | 0 |
| 4 | 1 | **1** | 0 | 1 | 1 |

Depois de **4 bordas**, o número inteiro está dentro do registrador. Lendo de Q3 para Q0: **1 0 1 1**. ✔️

### As quatro formas de entrar e sair

| Entrada → saída | Como funciona | Uso típico |
|---|---|---|
| **Série → paralelo** | bits entram um a um; saem todos juntos | expandir saídas (74HC595) |
| **Paralelo → paralelo** | entram todos juntos; saem todos juntos | guardar um número (CIs 74273, 74373) |
| **Paralelo → série** | entram todos juntos; saem um a um | ler muitas entradas com poucos fios |
| **Série → série** | entram e saem um a um | atrasar um sinal |

### Série e paralelo

O registrador de deslocamento permite **trocar a forma** de transmitir:

- **entra em série** (um fio, um bit por vez) → **sai em paralelo** (todas as saídas ao mesmo tempo).

Isso economiza fios: com **3 fios** (dado, clock e trava), um microcontrolador controla **8 saídas** ou mais.

### O 74HC595

O **74HC595** é um circuito integrado com:

1. um **registrador de deslocamento** de 8 bits (entrada serial DS, clock SHCP);
2. um **registrador de saída** de 8 bits (clock STCP, chamado de **trava** ou *latch*), que só copia o deslocamento quando recebe uma borda.

Por causa da trava, os LEDs ligados nas saídas **não piscam** enquanto os bits estão andando: o número aparece **todo de uma vez** no final.

> 🔗 O 74HC595 aparece na **aula 3.8** (como caixa-preta) e na **aula 4.7**, quando vamos programá-lo.

---

## 🎬 Vídeos

- 🎬 Registradores de deslocamento (19 min) — trechos:
  - [1:40 — como os dados entram e andam](https://youtu.be/A7F25KTV-z0?t=100)
  - [2:17 — série → paralelo](https://youtu.be/A7F25KTV-z0?t=137)
  - [4:31 — exemplo passo a passo: a ordem dos bits](https://youtu.be/A7F25KTV-z0?t=271)
  - [6:57 — paralelo → paralelo](https://youtu.be/A7F25KTV-z0?t=417)
  - [7:42 — paralelo → série](https://youtu.be/A7F25KTV-z0?t=462)
  - [12:35 — série → série](https://youtu.be/A7F25KTV-z0?t=755)
- 🎬 Estruturas trava (latch) (13 min) — trechos:
  - [1:21 — o CI 74273: oito flip-flops D em paralelo](https://youtu.be/RyOLviizcdg?t=81)
  - [4:01 — saída tri-state e o CI 74373](https://youtu.be/RyOLviizcdg?t=241)
- 🎬 [Registrador de deslocamento 74HC595: teoria de funcionamento e aplicação com Arduino](https://youtu.be/hJx7iNvL83A) — 25 min

> ⚠️ O vídeo do 74HC595 usa Arduino (linguagem C). Assista **só a parte de teoria** (pinos e funcionamento) — a parte de programação não faz parte deste curso.

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Simulador de flip-flops](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/simulador-flip-flops.html?ff=D), aba **D**: o flip-flop D é a "casa" de um registrador. Faça D = 1, 1, 0, 1 com uma borda depois de cada valor e compare com a coluna Q0 da tabela do exemplo.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quantos flip-flops D são necessários para um registrador de 8 bits?

**2.** Qual é a diferença entre registrador paralelo e de deslocamento?

🟡 **Aplicando**

**3.** Um registrador de deslocamento de 4 bits começa zerado. Envie o número **0110** (comece pelo bit de menor peso). Monte a tabela como no exemplo.

**4.** Quantas bordas de clock são necessárias para colocar 8 bits num registrador de deslocamento?

🔴 **Desafio**

**5.** Por que o 74HC595 precisa da **trava** (STCP)? O que aconteceria com os LEDs sem ela?

**6.** Quantos fios um microcontrolador precisa para controlar 16 LEDs com dois 74HC595 em cascata? (Pesquise o pino Q7S.)

---

## 📌 Resumo

- **Registrador:** vários flip-flops D com o mesmo clock.
- **Paralelo:** todos os bits entram juntos. **Deslocamento:** os bits andam uma casa por borda.
- **Série → paralelo:** economiza fios.
- **74HC595:** deslocamento de 8 bits + trava de saída.

---

## 📚 Para saber mais

Leituras recomendadas (procure **registradores** e **registradores de deslocamento**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.6](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-6-flip-flops-t-e-d) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.8 — Contadores e divisores →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-8-contadores-e-divisores)
