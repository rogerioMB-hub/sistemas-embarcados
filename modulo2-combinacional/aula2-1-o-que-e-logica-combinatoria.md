---
layout: default
title: "2.1 — O que é lógica combinatória"
---

# 2.1 — O que é lógica combinatória

> ⏱️ **Tempo estimado:** 20 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Variável lógica → 3. Circuito combinacional → 4. Combinacional × sequencial → 5. Exemplo → 6. Exercícios → 7. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar o que é uma **variável lógica**;
- dizer o que é um **circuito combinacional**;
- diferenciar um circuito **combinacional** de um circuito **com memória** (sequencial).

---

## 💡 Conceito

### Variável lógica

No Módulo 1 vimos que os circuitos digitais trabalham com **bits**: 0 ou 1.

Uma **variável lógica** é uma grandeza que só pode ter **dois valores**: 0 ou 1. Usamos letras maiúsculas para nomeá-las: A, B, C...

Exemplos na automação:

| Variável | Vale 0 | Vale 1 |
|---|---|---|
| Botão de partida (B) | solto | apertado |
| Sensor de nível (N) | tanque abaixo do nível | tanque no nível |
| Motor (M) | desligado | ligado |

### Circuito combinacional

Um **circuito combinacional** recebe uma ou mais variáveis de **entrada** e produz uma ou mais **saídas**.

A regra principal:

> Num circuito combinacional, a saída depende **somente das entradas daquele instante**.

Ou seja: se as entradas forem as mesmas, a saída será sempre a mesma. O circuito **não lembra** o que aconteceu antes.

![Diagrama de blocos: três entradas A, B e C entram numa caixa chamada circuito combinacional, que produz a saída S. A saída depende só das entradas de agora](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/combinacional-blocos.svg)

O nome vem daí: a saída é uma **combinação** das entradas.

### Combinacional × sequencial

Existe outro tipo de circuito, que estudaremos no Módulo 3: o **sequencial**. Ele tem **memória**.

| | Combinacional | Sequencial |
|---|---|---|
| A saída depende de... | só das entradas de agora | das entradas **e** do que aconteceu antes |
| Tem memória? | não | sim |
| Exemplo | comando bimanual de uma prensa | botão liga/desliga que "segura" o motor ligado |

Todo o Módulo 2 trata de circuitos **combinacionais**.

### Ferramentas que vamos usar

Para descrever um circuito combinacional existem quatro formas, e vamos aprender a passar de uma para outra:

1. **Regra em palavras** — "a prensa desce se os dois botões estiverem apertados"
2. **Tabela verdade** — lista todas as combinações de entrada e a saída de cada uma
3. **Equação lógica** — `S = A·B`
4. **Circuito** — desenho com portas lógicas

---

## ✏️ Exemplo

**Situação:** uma esteira só pode funcionar (S = 1) se o **botão de liga** estiver apertado (L = 1) **e** o **botão de emergência** estiver solto (E = 0).

- Entradas: L e E. Saída: S.
- É combinacional? **Sim.** Para saber se a esteira funciona, basta olhar os dois botões **agora**. Não importa o que aconteceu antes.

Nas próximas aulas vamos escrever a tabela verdade e a equação deste tipo de situação.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quantos valores uma variável lógica pode ter? Quais são?

**2.** Dê dois exemplos de variáveis lógicas da sua casa ou do seu trabalho. Diga o que significa 0 e 1 em cada uma.

🟡 **Aplicando**

**3.** Um alarme toca quando o sensor de fumaça detecta fumaça. Esse circuito é combinacional? Por quê?

**4.** Uma lâmpada acende com um toque no botão e só apaga com outro toque. Esse circuito é combinacional ou sequencial? Explique.

🔴 **Desafio**

**5.** Uma bomba d'água liga quando o tanque está vazio e **continua ligada** até o tanque encher, mesmo que o sensor de "vazio" desligue no meio do caminho. Esse circuito precisa de memória? Explique com suas palavras.

---

## 📌 Resumo

- **Variável lógica:** só vale 0 ou 1.
- **Circuito combinacional:** a saída depende **só** das entradas daquele instante. Não tem memória.
- **Circuito sequencial:** tem memória (Módulo 3).
- Um circuito combinacional pode ser descrito por **palavras**, **tabela verdade**, **equação** ou **desenho**.

---

## 📚 Para saber mais

Leituras recomendadas (procure a introdução aos **circuitos lógicos**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.2 — Portas lógicas E, OU e NÃO →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-2-portas-e-ou-nao)
