---
layout: default
title: "3.6 — Flip-flops T e D"
---

# 3.6 — Flip-flops T e D

> ⏱️ **Tempo estimado:** 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Dois JK "simplificados" → 3. Flip-flop T → 4. Divisor por 2 → 5. Flip-flop D → 6. Memória de 1 bit → 7. Vídeos → 8. Pratique → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- obter os flip-flops **T** e **D** a partir do **JK**;
- explicar por que o T é um **divisor de frequência por 2**;
- explicar por que o D é uma **memória de 1 bit**.

---

## 💡 Conceito

### Dois JK "simplificados"

O JK tem quatro comportamentos (memória, seta, reseta, inverte). Muitas vezes só precisamos de **um ou dois** deles. Ligando J e K de jeitos diferentes, obtemos dois flip-flops muito usados:

![À esquerda, o flip-flop T: J e K ligados juntos numa entrada T. À direita, o flip-flop D: D vai para J e, passando por uma porta NÃO, para K](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/t-e-d.svg)

### Flip-flop T (*toggle* = alternar)

**J e K ligados juntos** numa entrada só, chamada **T**:

| T | Q depois da borda |
|:-:|---|
| 0 | mantém (J = K = 0) |
| 1 | **inverte** (J = K = 1) |

### O divisor de frequência por 2

Com **T = 1**, Q inverte a **cada** borda do clock. Então Q leva **dois pulsos** de clock para completar um ciclo:

![Clock com oito pulsos e, embaixo, Q invertendo a cada borda de subida: Q tem metade da frequência do clock](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/divisor-por-2.svg)

> 🔑 A frequência de Q é **metade** da frequência do clock. O flip-flop T é um **divisor de frequência por 2**. Ligando vários em fila, montamos **contadores** (aula 3.8).

### Flip-flop D (*data* = dado)

**K recebe o inverso de J**, por uma porta NÃO. A entrada única se chama **D**:

| D | J | K | Q depois da borda |
|:-:|:-:|:-:|---|
| 0 | 0 | 1 | **0** (reseta) |
| 1 | 1 | 0 | **1** (seta) |

> 🔑 Na borda do clock, **Q copia D**. Entre uma borda e outra, Q **guarda** o valor.

### Memória de 1 bit

O flip-flop D é uma **célula de memória de 1 bit**: o clock diz **quando** guardar, e D diz **o quê**.

- Vários D lado a lado = um **registrador** (aula 3.7).
- Milhões deles = parte da **memória** de um microcontrolador (Módulo 4).

### Na prática: o CI 7474

O **7474** traz **dois flip-flops D** num só chip, cada um com clock e com **Preset** e **Clear** — que, como no JK, têm **prioridade** sobre o clock e sobre o D.

### E o latch?

Existe uma versão do D que responde por **nível** (enquanto o clock está em 1, Q acompanha D). Ela se chama **latch** (trava). O vídeo de estruturas trava mostra como ela é usada para **segurar** um valor.

---

## 🎬 Vídeos

- 🎬 Lógica sequencial: FFs T e D (10 min) — trechos:
  - [1:36 — flip-flop T: J e K juntos](https://youtu.be/7krshjt_24g?t=96)
  - [3:11 — o divisor de frequência por 2](https://youtu.be/7krshjt_24g?t=191)
  - [4:28 — flip-flop D: J e K opostos](https://youtu.be/7krshjt_24g?t=268)
  - [8:12 — memória de 1 bit e registradores](https://youtu.be/7krshjt_24g?t=492)
- 🎬 Flip-flop tipo D – breve introdução (8 min) — trechos:
  - [0:55 — D ligado ao J e invertido no K](https://youtu.be/vZQWCGPgz3s?t=55)
  - [1:40 — o CI 7474: dois flip-flops D com Preset e Clear](https://youtu.be/vZQWCGPgz3s?t=100)
- 🎬 Estruturas trava (latch) (13 min) — trechos *(complemento)*:
  - [0:24 — relembrando o flip-flop D](https://youtu.be/RyOLviizcdg?t=24)
  - [7:19 — exemplo prático: jogo de reflexos que "trava" quem apertou primeiro](https://youtu.be/RyOLviizcdg?t=439)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Flip-flop D, Q começa em 0. Em cada linha, D tem um valor e depois chega uma borda:

| Borda | D | Q |
|:-:|:-:|:-:|
| 1 | 1 | **1** |
| 2 | 1 | **1** |
| 3 | 0 | **0** |
| 4 | 1 | **1** |

Q é sempre o valor de D **no momento da borda**.

---

## 🧰 Pratique

No [🧰 Simulador de flip-flops](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/simulador-flip-flops.html?ff=T):

1. Aba **T**, com T = 1: dê 8 pulsos. Conte quantas vezes Q foi para 1. Compare com o desenho do divisor.
2. Aba **D**: mude D **sem** dar pulso. Q muda? Agora dê um pulso.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Como se obtém um flip-flop T a partir de um JK? E um D?

**2.** O que acontece com Q num flip-flop T quando T = 0?

🟡 **Aplicando**

**3.** Um clock de **1000 Hz** entra num flip-flop T com T = 1. Qual é a frequência de Q?

**4.** Flip-flop D, Q começa em 1. Valores de D nas bordas: 0, 0, 1, 0, 1. Escreva Q após cada borda e desenhe o diagrama de tempo.

🔴 **Desafio**

**5.** Dois flip-flops T em fila: o Q do primeiro serve de clock para o segundo. O clock tem 1000 Hz. Qual é a frequência na saída do segundo? E se fossem 4 flip-flops?

**6.** Por que o D é chamado de "memória de 1 bit"? Dê um exemplo de uso.

---

## 📌 Resumo

- **T** = JK com J e K juntos: T = 1 **inverte** → **divisor de frequência por 2**.
- **D** = JK com K = inverso de J: na borda, **Q copia D** → **memória de 1 bit**.
- **Latch:** o D que responde por nível.

---

## 📚 Para saber mais

Leituras recomendadas (procure **flip-flops T e D** e **latch**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.5](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-5-mestre-escravo-e-borda) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.7 — Registradores →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-7-registradores)
