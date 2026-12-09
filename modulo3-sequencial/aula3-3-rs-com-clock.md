---
layout: default
title: "3.3 — Flip-flop RS com clock"
---

# 3.3 — Flip-flop RS com clock

> ⏱️ **Tempo estimado:** 20 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Por que um clock → 3. O circuito → 4. Clock = 0 → 5. Clock = 1 → 6. Tabela e símbolo → 7. Vídeo → 8. Pratique → 9. Exercícios → 10. Resumo

> 📌 A partir desta aula, o flip-flop RS da aula 3.2 vira um **bloco pronto**. Não vamos mais analisar as portas de dentro dele: só o que colocamos **em volta**.

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar para que serve a entrada de **clock** (habilitação);
- prever a saída do RS com clock quando o clock é **0** e quando é **1**;
- reconhecer o **símbolo** do RS com clock.

---

## 💡 Conceito

### Por que um clock

No RS da aula 3.2, qualquer mudança em S ou R aparece **na hora** na saída. Num sistema com vários flip-flops, isso vira bagunça: cada um muda num momento diferente.

A ideia é acrescentar uma entrada que diga **quando** o flip-flop pode "escutar" S e R. Essa entrada é o **clock** (C), que funciona como uma **habilitação**.

### O circuito

Trocamos os dois inversores da entrada do RS por **duas portas NÃO-E**, que recebem também o clock C:

![As entradas S e R passam cada uma por uma porta NÃO-E que também recebe o clock C; as saídas dessas portas vão para o flip-flop RS de duas portas NÃO-E realimentadas](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/rs-clock.svg)

### Clock = 0: o flip-flop não escuta

Com **C = 0**, as duas portas NÃO-E da entrada recebem um 0 → as duas saídas vão para **1**, não importa o valor de S e R.

Para o bloco RS, receber 1 e 1 nas portas internas é a mesma situação de S = R = 0 na aula 3.2: **memória**.

> 🔑 **Clock = 0 → Q não muda.** S e R podem mudar à vontade: o flip-flop ignora.

### Clock = 1: o flip-flop funciona como o RS

Com **C = 1**, cada porta NÃO-E de entrada funciona como um **inversor** de S e de R — exatamente os inversores da aula 3.2.

> 🔑 **Clock = 1 → funciona como o RS comum** (seta, reseta, memória, proibido).

### Tabela e símbolo

| C | S | R | Q |
|:-:|:-:|:-:|---|
| 0 | x | x | **mantém** (não escuta) |
| 1 | 0 | 0 | mantém (memória) |
| 1 | 1 | 0 | 1 (seta) |
| 1 | 0 | 1 | 0 (reseta) |
| 1 | 1 | 1 | proibido |

(**x** = tanto faz.)

No símbolo, aparece uma terceira entrada, **C** (ou **CLK**), entre S e R.

> 📌 Este flip-flop responde **enquanto** o clock está em 1 (por **nível**). Se S ou R mudarem durante esse tempo, Q muda junto. Na aula 3.5 veremos por que isso pode ser um problema, e como a **borda** resolve.

---

## 🎬 Vídeo

🎬 Lógica sequencial: FF RS com clock (5 min) — trechos:

- [0:56 — para que serve o clock: habilitação](https://youtu.be/QiwH0fshlIQ?t=56)
- [1:18 — o circuito com portas NÃO-E](https://youtu.be/QiwH0fshlIQ?t=78)
- [2:40 — clock = 0 e clock = 1 na tabela](https://youtu.be/QiwH0fshlIQ?t=160)
- [3:52 — o símbolo](https://youtu.be/QiwH0fshlIQ?t=232)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Q começa em 0. Acompanhe:

| Passo | C | S | R | Q | Por quê |
|:-:|:-:|:-:|:-:|:-:|---|
| 1 | 0 | 1 | 0 | **0** | clock em 0: não escuta |
| 2 | 1 | 1 | 0 | **1** | clock em 1: seta |
| 3 | 0 | 0 | 1 | **1** | clock em 0: ignora o R |
| 4 | 1 | 0 | 1 | **0** | clock em 1: reseta |

Repare no passo 3: R = 1, mas Q **não** foi para 0, porque o clock estava em 0.

---

## 🧰 Pratique

No [🧰 Simulador de flip-flops](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/simulador-flip-flops.html?ff=RSC), aba **RS com clock**:

1. Reproduza os 4 passos do exemplo e confira no diagrama de tempo.
2. Com o clock em 1, mude S e R várias vezes. Q acompanha?

---

## 📝 Exercícios

🟢 **Para começar**

**1.** O que acontece com Q quando o clock está em 0?

**2.** Com o clock em 1, o RS com clock se comporta como qual flip-flop?

🟡 **Aplicando**

**3.** Q começa em 1. Preencha Q: (C, S, R) = (0, 0, 1) → ? · (1, 0, 1) → ? · (0, 1, 0) → ? · (1, 0, 0) → ?

**4.** Desenhe o diagrama de tempo (C, S, R e Q) do exercício 3.

🔴 **Desafio**

**5.** Explique por que, com C = 0, as saídas das portas NÃO-E de entrada valem 1, e por que isso significa "memória" para o bloco RS.

---

## 📌 Resumo

- O **clock** decide **quando** o flip-flop escuta S e R.
- **C = 0:** Q não muda. **C = 1:** funciona como o RS.
- Responde por **nível** (enquanto C = 1). A **borda** vem na aula 3.5.

---

## 📚 Para saber mais

Leituras recomendadas (procure **flip-flop RS com entrada de clock**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.2](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-2-flip-flop-rs) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.4 — Flip-flop JK →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-4-flip-flop-jk)
