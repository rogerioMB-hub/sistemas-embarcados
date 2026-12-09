---
layout: default
title: "3.8 — Contadores e divisores de frequência"
---

# 3.8 — Contadores e divisores de frequência

> ⏱️ **Tempo estimado:** 35 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Divisores em cascata → 3. O contador → 4. Contando de 0 a 15 → 5. Um primeiro contato com o ESP32 → 6. Vídeo → 7. Exercícios → 8. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- ligar flip-flops T **em cascata** para dividir a frequência;
- explicar como esses flip-flops formam um **contador binário**;
- reconhecer um contador funcionando num circuito com **microcontrolador**.

---

## 💡 Conceito

### Divisores em cascata

Na aula 3.6, um flip-flop T com T = 1 dividia a frequência por **2**. Se o **Q** dele servir de **clock** para outro flip-flop T, este divide **de novo** por 2:

| Flip-flops em cascata | Divide por |
|:-:|:-:|
| 1 | 2 |
| 2 | 4 |
| 3 | 8 |
| 4 | 16 |
| n | 2ⁿ |

> 💡 Relógios digitais usam essa ideia: um cristal oscila a 32 768 Hz. Dividindo por 2 quinze vezes (2¹⁵ = 32 768), obtém-se **1 pulso por segundo**.

### O contador

Agora olhe para as saídas **Q0, Q1, Q2, Q3** juntas, como um **número binário** (Q0 é o bit de menor peso):

![Quatro flip-flops T com T = 1; o clock entra no primeiro e o Q de cada um é o clock do seguinte; as saídas Q0 a Q3 formam um número binário](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/contador-assincrono.svg)

> 📌 Neste desenho, cada flip-flop muda na **borda de descida** do Q anterior (quando ele volta de 1 para 0). É assim que a contagem fica **crescente**.

### Contando de 0 a 15

| Pulsos de clock | Q3 | Q2 | Q1 | Q0 | Decimal |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 0 | 1 | 1 |
| 2 | 0 | 0 | 1 | 0 | 2 |
| 3 | 0 | 0 | 1 | 1 | 3 |
| 4 | 0 | 1 | 0 | 0 | 4 |
| ... | | | | | ... |
| 15 | 1 | 1 | 1 | 1 | 15 |
| 16 | 0 | 0 | 0 | 0 | 0 (recomeça) |

Repare nas colunas: **Q0 alterna a cada pulso**, Q1 a cada 2, Q2 a cada 4, Q3 a cada 8 — é o mesmo padrão da tabela verdade da aula 2.3!

Com **4** flip-flops, o contador vai de **0 a 15** (16 estados = 2⁴). Com **n** flip-flops, de 0 a 2ⁿ − 1.

> 📖 Este contador é **assíncrono**: os flip-flops não mudam todos ao mesmo tempo (um "puxa" o outro). Existem também contadores **síncronos**, com o mesmo clock em todos.

---

## 🖥️ Um primeiro contato com o ESP32

Até aqui, tudo foi feito com portas e flip-flops. Agora você vai ver um **microcontrolador** fazendo um contador.

No projeto abaixo, um **ESP32** envia números para um **74HC595** (aula 3.7), e 8 LEDs mostram a contagem em **binário**, de 0 a 255.

🔗 **Projeto no Wokwi:** *(link em breve)* <!-- TODO: link após validação do professor -->

**O que fazer:**

1. Abra o projeto e aperte ▶ (play).
2. Observe os LEDs. O da **direita** é o Q0.
3. Responda: qual LED pisca mais rápido? Qual pisca mais devagar? Isso lembra o quê?

> 📌 Você **não precisa** entender o programa agora. Ele é uma "caixa-preta": só observe o comportamento. Na **aula 4.5** vamos **abrir a caixa** e ler esse programa juntos.

---

## 🎬 Vídeo

- 🎬 [Lógica sequencial: FFs T e D — 3:11: divisor de frequência e contagem](https://youtu.be/7krshjt_24g?t=191)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quantos flip-flops T são necessários para dividir uma frequência por 8?

**2.** Até quanto conta um contador de 3 flip-flops?

🟡 **Aplicando**

**3.** Um clock de 1 kHz entra num contador de 4 flip-flops. Qual é a frequência em Q0? E em Q3?

**4.** Complete a tabela de contagem de 4 bits da linha 5 até a linha 14.

🔴 **Desafio**

**5.** No projeto do Wokwi, o LED da direita troca a cada 0,5 s. De quanto em quanto tempo troca o LED da esquerda (Q7)? Quanto tempo leva para a contagem completa recomeçar?

**6.** Pesquise: como fazer um contador que conte só de 0 a 9 (contador **década**)? Dica: use o **Clear** da aula 3.4.

---

## 📌 Resumo

- Flip-flops T **em cascata**: cada um divide a frequência por 2 → n flip-flops dividem por **2ⁿ**.
- As saídas juntas formam um **contador binário** de 0 a 2ⁿ − 1.
- Um microcontrolador pode fazer o mesmo, usando um registrador como o **74HC595**.

**Fim do Módulo 3.** No Módulo 4, vamos conhecer por dentro o microcontrolador que você acabou de ver funcionando.

---

## 📚 Para saber mais

Leituras recomendadas (procure **contadores assíncronos** e **divisores de frequência**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.7](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-7-registradores) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/)
