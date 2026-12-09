---
layout: default
title: "3.2 — O flip-flop RS"
---

# 3.2 — O flip-flop RS

> ⏱️ **Tempo estimado:** 35 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. O circuito → 3. Seta → 4. Memória → 5. Reseta → 6. O estado proibido → 7. Tabela e símbolo → 8. Vídeo → 9. Pratique → 10. Exercícios → 11. Resumo

> 📌 Este é o **único** flip-flop que analisamos por dentro, porta por porta. Os próximos vão usar o RS como um **bloco pronto**.

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar como duas portas realimentadas **guardam um bit**;
- usar as entradas **S** (seta) e **R** (reseta);
- reconhecer o **estado proibido**;
- montar a tabela do flip-flop RS.

---

## 💡 Conceito

### O circuito

O flip-flop RS é feito com **duas portas NÃO-E** (aula 2.2) cujas saídas **voltam** para a entrada da outra (realimentação). Na frente de cada entrada há uma porta **NÃO**, para que S e R funcionem com **1**.

![Flip-flop RS: S passa por uma porta NÃO e chega à porta NÃO-E de cima, que gera Q; R passa por uma porta NÃO e chega à porta NÃO-E de baixo, que gera Q barrado; Q e Q barrado se cruzam e voltam para a outra porta](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/rs-nand.svg)

- **S** (*set*) = **seta**: coloca Q em 1.
- **R** (*reset*) = **reseta**: coloca Q em 0.

Lembre a regra da NÃO-E: **basta uma entrada em 0 para a saída ser 1**. E como S e R passam por inversores, as portas NÃO-E recebem **<span class="ov">S</span>** e **<span class="ov">R</span>**.

### 1) Setar: S = 1, R = 0

1. <span class="ov">S</span> = 0 chega à porta de cima → **Q = 1** (basta uma entrada em 0).
2. Na porta de baixo: <span class="ov">R</span> = 1 e Q = 1 (realimentação) → **Q̄ = 0**.

Resultado: **Q = 1**.

### 2) Memória: S = 0, R = 0

Agora soltamos o S. As duas portas NÃO-E recebem 1 vindo dos inversores. Q era 1:

1. Porta de baixo: <span class="ov">R</span> = 1 e Q = 1 → Q̄ continua **0**.
2. Porta de cima: <span class="ov">S</span> = 1 e Q̄ = 0 → Q continua **1**.

> 🔑 Com S = R = 0, o circuito **se segura sozinho** no valor que já tinha. Isso é a **memória**.

### 3) Resetar: S = 0, R = 1

1. <span class="ov">R</span> = 0 chega à porta de baixo → **Q̄ = 1**.
2. Porta de cima: <span class="ov">S</span> = 1 e Q̄ = 1 → **Q = 0**.

Resultado: **Q = 0**. Ao voltar R para 0, o circuito **guarda** o 0.

### 4) O estado proibido: S = 1, R = 1

As duas portas NÃO-E recebem um 0 → **Q = 1 e Q̄ = 1**. Mas Q e Q̄ deveriam ser sempre **opostos**!

Pior: se S e R voltarem para 0 **ao mesmo tempo**, não dá para prever se Q ficará em 0 ou em 1.

> ⚠️ Por isso a combinação **S = R = 1 é proibida** no flip-flop RS. Na aula 3.4, o flip-flop JK resolve esse problema.

### Tabela e símbolo

| S | R | Q | O que faz |
|:-:|:-:|:-:|---|
| 0 | 0 | Q (anterior) | **memória** |
| 1 | 0 | 1 | **seta** |
| 0 | 1 | 0 | **reseta** |
| 1 | 1 | — | **proibido** |

No símbolo, o flip-flop vira um **retângulo** com as entradas S e R à esquerda e as saídas Q e Q̄ à direita. Você vê esse símbolo no simulador.

> 📖 Também é possível montar o RS com portas **NÃO-OU**, sem os inversores. A tabela é a mesma; só o estado proibido dá Q = Q̄ = 0 em vez de 1.

---

## 🎬 Vídeo

🎬 Lógica sequencial: o flip-flop RS — trechos:

- [3:31 — análise dos estados, porta por porta](https://youtu.be/PJ0CZQNGN-g?t=211) (até 13:04)
- [13:35 — a tabela resumida: memória, reseta, seta e proibido](https://youtu.be/PJ0CZQNGN-g?t=815) (até 15:34)
- [16:41 — para que serve: base de registradores, memórias e do JK](https://youtu.be/PJ0CZQNGN-g?t=1001)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido — partida e parada de motor

Um motor tem dois botões: **LIGA** (ligado em S) e **DESLIGA** (ligado em R). O motor é a saída Q.

| Passo | Ação | S | R | Q (motor) |
|:-:|---|:-:|:-:|:-:|
| 1 | ninguém aperta nada | 0 | 0 | 0 |
| 2 | aperta LIGA | 1 | 0 | **1** |
| 3 | solta LIGA | 0 | 0 | **1** (memória!) |
| 4 | aperta DESLIGA | 0 | 1 | **0** |
| 5 | solta DESLIGA | 0 | 0 | **0** (memória) |

O motor continua ligado no passo 3, mesmo com o botão solto. É o mesmo comportamento do **selo** (contato de selo) dos comandos elétricos.

---

## 🧰 Pratique

Abra o [🧰 Simulador de flip-flops](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/simulador-flip-flops.html?ff=RS) na aba **RS**:

1. Reproduza os 5 passos do exemplo do motor e observe o **diagrama de tempo**.
2. Coloque S = 1 e R = 1. Leia a mensagem e veja Q e Q̄.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** O que fazem as entradas S e R?

**2.** Por que S = R = 0 é chamado de "memória"?

🟡 **Aplicando**

**3.** Q começa em 0. Aplique, em sequência: (S, R) = (1, 0), (0, 0), (0, 0), (0, 1), (0, 0), (1, 0). Escreva o valor de Q após cada passo.

**4.** Desenhe o diagrama de tempo do exercício 3 (S, R e Q).

🔴 **Desafio**

**5.** Explique, porta por porta, por que S = R = 1 deixa Q = Q̄ = 1.

**6.** Compare o flip-flop RS com o **contato de selo** de um comando elétrico de partida de motor. O que corresponde a S, a R e a Q?

---

## 📌 Resumo

- Flip-flop RS: duas portas **NÃO-E** com **realimentação** (e inversores nas entradas).
- S = 1 **seta** (Q = 1) · R = 1 **reseta** (Q = 0) · S = R = 0 **memória**.
- S = R = 1 é **proibido**.

---

## 📚 Para saber mais

Leituras recomendadas (procure **flip-flop RS básico**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.1](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-1-o-que-e-logica-sequencial) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.3 — RS com clock →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-3-rs-com-clock)
