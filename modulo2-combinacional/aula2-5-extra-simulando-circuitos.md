---
layout: default
title: "2.5 extra — Simulando circuitos lógicos"
---

# 2.5 extra — Simulando circuitos lógicos

> ⏱️ **Tempo estimado:** 30 a 45 minutos (opcional)
>
> 📋 **Roteiro:** 1. Objetivos → 2. Por que simular → 3. Logic Circuit → 4. Tinkercad com CIs TTL → 5. Atividade → 6. Resumo

> 📌 Esta é uma **aula extra**. Ela não é obrigatória para seguir o curso, mas ajuda muito a "ver" os circuitos funcionando.

---

## 🎯 Objetivos

- montar um circuito lógico num **simulador** e testar todas as linhas da tabela verdade;
- conhecer os **circuitos integrados (CIs)** que contêm as portas lógicas.

---

## 💡 Conceito

### Por que simular

Num simulador você monta o circuito na tela, liga e desliga as entradas e vê a saída. Assim é possível:

- testar sem precisar de componentes;
- conferir a tabela verdade linha por linha;
- encontrar erros de ligação antes de montar na bancada.

### Logic Circuit

Um simulador simples, feito só para portas lógicas. Bom para começar.

🎬 [Lógica combinatória: simulando circuitos lógicos com Logic circuit](https://youtu.be/tpCRCtG8QYY) — 14 min

### Tinkercad com CIs TTL

No Tinkercad as portas vêm dentro de **circuitos integrados** (CIs), como na bancada. Cada CI da família TTL 74xx tem várias portas iguais:

| CI | Contém |
|---|---|
| 7408 | 4 portas E de 2 entradas |
| 7432 | 4 portas OU de 2 entradas |
| 7404 | 6 portas NÃO |

🎬 Lógica combinatória: implementando circuitos lógicos com família TTL utilizando Tinkercad — 22 min <!-- TODO: ID do vídeo -->
*(link do vídeo em breve — enquanto isso, procure-o na [playlist](https://www.youtube.com/playlist?list=PLlWeKm8QihiyOLJlzuuNU0RN2CWP5Ejto))*

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Atividade

1. Escolha um simulador (Logic Circuit ou Tinkercad).
2. Monte o circuito de S = A·B + <span class="ov">C</span> (aula 2.4).
3. Teste as **8 combinações** de entrada e anote a saída.
4. Compare com a tabela da aula 2.3 ou com o [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html).

---

## 📌 Resumo

- Simular permite testar o circuito e conferir a tabela verdade sem componentes.
- Na bancada, as portas vêm dentro de **CIs**: 7408 (E), 7432 (OU), 7404 (NÃO).

---

[← Voltar: 2.5](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-5-tabela-verdade-para-equacao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.6 — Postulados →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-6-postulados)
