---
layout: default
title: "2.4 — Do circuito para a equação (e vice-versa)"
---

# 2.4 — Do circuito para a equação (e vice-versa)

> ⏱️ **Tempo estimado:** 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Da equação para o circuito → 3. Do circuito para a equação → 4. Vídeos → 5. Pratique → 6. Exercícios → 7. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- desenhar o **circuito** de uma equação usando portas E, OU e NÃO;
- escrever a **equação** de um circuito desenhado.

---

## 💡 Conceito

A equação e o circuito dizem a mesma coisa. Cada operação da equação vira uma porta no desenho:

| Na equação | No circuito |
|---|---|
| · (E) | porta E |
| + (OU) | porta OU |
| barra (NÃO) | porta NÃO (ou bolinha) |

### Da equação para o circuito

Siga a **mesma ordem de cálculo** da aula 2.3: parênteses → NÃO → E → OU. Desenhe as portas **da esquerda (entradas) para a direita (saída)**.

**Exemplo:** S = A·B + <span class="ov">C</span>

1. **A·B** → uma porta E com as entradas A e B.
2. **<span class="ov">C</span>** → uma porta NÃO com a entrada C.
3. **... + ...** → uma porta OU juntando os dois resultados. A saída dela é S.

![Circuito: A e B entram numa porta E; C entra numa porta NÃO; as duas saídas entram numa porta OU, que gera S = A·B + C barrado](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/circuito-exemplo1.svg)

### Do circuito para a equação

Faça o caminho contrário: **escreva a expressão na saída de cada porta**, da esquerda para a direita. A última porta dá a equação completa.

**Exemplo:**

![Circuito: A e B entram numa porta OU (passo 1: A + B); C entra numa porta NÃO (passo 2: C barrado); as duas saídas entram numa porta E (passo 3: S = (A + B)·C barrado)](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/circuito-exemplo2.svg)

1. Saída da porta OU: **A + B**
2. Saída da porta NÃO: **<span class="ov">C</span>**
3. Saída da porta E: junta os dois → **S = (A + B)·<span class="ov">C</span>**

> ⚠️ Os **parênteses** são obrigatórios aqui. Sem eles, A + B·<span class="ov">C</span> seria lido como A + (B·<span class="ov">C</span>), porque o E é feito antes do OU. Seria outro circuito!

---

## 🎬 Vídeos

- 🎬 [Lógica combinatória: obtendo circuitos a partir de equações lógicas](https://youtu.be/fO-P9bS3Sqc) — 9 min
- 🎬 [Lógica combinatória: equação lógica a partir de um circuito](https://youtu.be/xjUAkbFar50) — 5 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

1. No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), digite `(A+B).C'` e depois `A+B.C'`. As tabelas são diferentes? Isso mostra a importância dos parênteses.
2. Se quiser montar e testar circuitos com portas, veja a aula extra [2.5-extra — Simulando circuitos](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-5-extra-simulando-circuitos).

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Desenhe o circuito de: **a)** S = A + <span class="ov">B</span> **b)** S = <span class="ov">A</span>·B

🟡 **Aplicando**

**2.** Desenhe o circuito de: **a)** S = A·B + C·D **b)** S = (A + B)·(C + D) **c)** S = <span class="ov">A·B</span>

**3.** Um circuito tem uma porta E com entradas A e <span class="ov">B</span>, e uma porta E com entradas <span class="ov">A</span> e B. As duas saídas vão para uma porta OU. Escreva a equação.

🔴 **Desafio**

**4.** Desenhe os circuitos de S = <span class="ov">A + B</span> e de S = <span class="ov">A</span> + <span class="ov">B</span>. Quantas portas cada um usa? Eles fazem a mesma coisa? (Use a tabela verdade para responder.)

---

## 📌 Resumo

- Cada operação vira uma porta: **· → E**, **+ → OU**, **barra → NÃO**.
- **Equação → circuito:** siga a ordem de cálculo, das entradas para a saída.
- **Circuito → equação:** escreva a expressão na saída de cada porta, da esquerda para a direita.
- Use **parênteses** sempre que um OU precisar ser feito antes de um E.

---

## 📚 Para saber mais

Leituras recomendadas (procure **circuitos lógicos a partir de expressões**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.3](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-3-equacao-para-tabela-verdade) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.5 — Da tabela verdade para a equação →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-5-tabela-verdade-para-equacao)
