---
layout: default
title: "3.1 — O que é lógica sequencial"
---

# 3.1 — O que é lógica sequencial

> ⏱️ **Tempo estimado:** 20 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Um circuito que lembra → 3. Estado → 4. Realimentação → 5. Clock → 6. O caminho do módulo → 7. Vídeo → 8. Exemplo → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar a diferença entre circuito **combinacional** e **sequencial**;
- dizer o que é o **estado** de um circuito;
- explicar para que serve o **clock**.

---

## 💡 Conceito

### Um circuito que lembra

No Módulo 2, a saída dependia **só das entradas de agora**. Mas pense num botão de partida de motor do tipo **"pulso"**: você aperta e solta, e o motor **continua ligado**. O circuito precisa **lembrar** que o botão foi apertado.

Isso um circuito combinacional não consegue fazer. Precisamos de um circuito **sequencial**.

> Num circuito **sequencial**, a saída depende das **entradas de agora** e também do que **aconteceu antes**.

### Estado

O "que aconteceu antes" fica guardado no circuito como um **estado**: um bit que vale 0 ou 1 e que **fica guardado** até alguma entrada mudá-lo.

Nos flip-flops, o estado se chama **Q**. Quase sempre também existe a saída invertida, **Q̄** (Q barrado).

### Realimentação

Como um circuito "guarda" um bit? Ligando a **saída de volta na entrada**. Isso se chama **realimentação**. A saída passa a influenciar a própria saída, e o valor se mantém sozinho.

![À esquerda, um circuito combinacional: a saída depende só das entradas de agora. À direita, um circuito sequencial com a saída voltando por um bloco de memória: a saída depende das entradas e do estado guardado](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/combinacional-x-sequencial.svg)

### Clock

Num sistema com muitos flip-flops, é importante que todos mudem **ao mesmo tempo**, de forma organizada. Para isso existe o **clock** (relógio): um sinal que fica alternando entre 0 e 1.

Os flip-flops com clock só **mudam de estado no momento que o clock manda**. Entre um pulso e outro, eles **guardam** o valor.

> 💡 O ESP32 e o Raspberry Pi Pico têm clocks de **milhões de pulsos por segundo**. É ele que dita o ritmo de tudo lá dentro.

### O caminho deste módulo

| Aula | Flip-flop | Ideia nova |
|---|---|---|
| 3.2 | RS | guardar um bit (analisado em detalhe) |
| 3.3 | RS com clock | escolher **quando** ele escuta |
| 3.4 | JK | acabar com o estado proibido |
| 3.5 | mestre-escravo | mudar só na **borda** do clock |
| 3.6 | T e D | versões simplificadas |
| 3.7 | registradores | vários flip-flops juntos |
| 3.8 | contadores | flip-flops que contam |

Cada flip-flop é construído **a partir do anterior**, como um bloco que vai ganhando peças em volta.

---

## 🎬 Vídeo

🎬 [Lógica sequencial: o flip-flop RS — 1:12: combinacional × sequencial](https://youtu.be/PJ0CZQNGN-g?t=72) (até 2:08)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo

**Situação:** um alarme dispara quando o sensor da porta abre, e **continua tocando** depois que a porta fecha, até alguém apertar "desligar".

- Se fosse combinacional, o alarme pararia assim que a porta fechasse.
- Como ele precisa **lembrar** que a porta abriu, o circuito é **sequencial**. O estado é "alarme disparado" (Q = 1) ou "não disparado" (Q = 0).

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Qual é a principal diferença entre um circuito combinacional e um sequencial?

**2.** O que é o **estado** de um circuito sequencial?

🟡 **Aplicando**

**3.** Classifique como combinacional ou sequencial: **a)** uma porta E **b)** o contador de pessoas de uma catraca **c)** o decodificador de 7 segmentos **d)** o botão liga/desliga de um ventilador que muda a cada toque.

**4.** Explique com suas palavras o que é **realimentação**.

🔴 **Desafio**

**5.** Na aula 2.1 (exercício 5), a bomba d'água precisava continuar ligada até o tanque encher. Explique, com o que aprendeu agora, por que ela precisa de um circuito sequencial.

---

## 📌 Resumo

- **Sequencial:** a saída depende das entradas **e do estado** (memória).
- O **estado** (Q) é guardado por **realimentação**.
- O **clock** organiza **quando** os flip-flops mudam.

---

## 📚 Para saber mais

Leituras recomendadas (procure **circuitos sequenciais** e **flip-flops**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.2 — O flip-flop RS →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-2-flip-flop-rs)
