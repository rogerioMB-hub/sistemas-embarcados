---
layout: default
title: "3.5 — Mestre-escravo e disparo por borda"
---

# 3.5 — Mestre-escravo e disparo por borda

> ⏱️ **Tempo estimado:** 25 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. O problema do nível → 3. Nível e borda → 4. Mestre-escravo → 5. Nomenclatura atual → 6. Vídeo → 7. Pratique → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar por que responder ao **nível** do clock pode causar problemas;
- diferenciar **nível** e **borda** do clock;
- explicar a ideia do flip-flop **mestre-escravo**;
- reconhecer o símbolo de um flip-flop **disparado por borda**.

---

## 💡 Conceito

### O problema do nível

O RS com clock e o JK das aulas 3.3 e 3.4 escutam as entradas **enquanto** o clock está em 1.

Imagine o JK com J = K = 1. Ele inverte Q... mas o clock **continua** em 1. Então ele inverte **de novo**, e de novo, várias vezes, até o clock voltar a 0. No fim, não dá para saber o valor de Q.

> Queremos que o flip-flop mude **uma única vez** por pulso de clock, num **instante** bem definido.

### Nível e borda

![Sinal de clock com os níveis 1 e 0 e as bordas de subida (de 0 para 1) e de descida (de 1 para 0)](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/bordas-clock.svg)

- **Nível:** o tempo em que o clock **fica** em 1 (ou em 0).
- **Borda:** o **instante** em que o clock **muda**:
  - **borda de subida** (↑): de 0 para 1;
  - **borda de descida** (↓): de 1 para 0.

Uma borda dura um instante. Se o flip-flop só mudar **na borda**, ele muda **uma vez só** por pulso.

### Mestre-escravo: dois blocos que se revezam

O flip-flop **mestre-escravo** usa **dois blocos** em sequência:

- **mestre:** um JK, que escuta J e K;
- **escravo:** um RS com clock, que copia o mestre e gera a saída Q.

O escravo recebe o clock **invertido**. Então:

1. Clock em 1 → o **mestre** escuta J e K; o escravo está parado (Q não muda).
2. Clock desce para 0 → o mestre para; o **escravo** copia o mestre → **Q muda agora**.

![Mestre (JK) seguido do escravo (RS com clock); o escravo recebe o clock invertido por uma porta NÃO](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/mestre-escravo.svg)

Resultado: Q só muda **na transição** do clock. Enquanto o clock fica parado num nível, J e K podem mudar à vontade sem afetar a saída. Isso dá **estabilidade** ao sistema.

### Nomenclatura atual: "disparado por borda"

Hoje, os circuitos integrados usam outras técnicas internas, mas o resultado é o mesmo: o flip-flop só muda **na borda**. Por isso falamos em **flip-flop disparado por borda** (em inglês, *edge-triggered*).

No símbolo, isso aparece como um **triângulo (>)** na entrada de clock:

| Símbolo na entrada de clock | Muda na... |
|---|---|
| **>** | borda de **subida** |
| **○>** (bolinha + triângulo) | borda de **descida** |

> 📌 O mestre-escravo do exemplo acima muda na borda de **descida**. No simulador do curso, os flip-flops mudam na borda de **subida**. A ideia é a mesma: **um instante, uma mudança**.

---

## 🎬 Vídeo

🎬 Lógica Sequencial: FF Master/slave (11 min) — trechos:

- [1:11 — por que usar bordas](https://youtu.be/3U3FEbW--vw?t=71)
- [2:16 — os dois blocos: mestre (JK) e escravo (RS com clock)](https://youtu.be/3U3FEbW--vw?t=136)
- [4:27 — funcionamento nas bordas](https://youtu.be/3U3FEbW--vw?t=267)
- [5:57 — simulação no Logisim](https://youtu.be/3U3FEbW--vw?t=357)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Simulador de flip-flops](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/simulador-flip-flops.html?ff=JK), aba **JK**:

1. Mude J e K várias vezes **sem** dar pulso de clock. Q muda?
2. Agora dê um pulso. Veja no diagrama de tempo: Q mudou **exatamente** na linha tracejada (a borda).
3. Compare com a aba **RS com clock**, que responde por nível: com o clock em 1, mude S e R. O que acontece?

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Qual é a diferença entre **nível** e **borda** do clock?

**2.** O que significa o triângulo (>) na entrada de clock de um flip-flop?

🟡 **Aplicando**

**3.** Explique, com suas palavras, o problema do JK disparado por nível quando J = K = 1.

**4.** No mestre-escravo, por que o escravo recebe o clock **invertido**?

🔴 **Desafio**

**5.** Desenhe um clock com 4 pulsos. Marque com ↑ as bordas de subida e com ↓ as de descida. Depois, desenhe a saída Q de um JK disparado por **borda de descida**, com J = K = 1 e Q começando em 0.

---

## 📌 Resumo

- Responder ao **nível** pode fazer o flip-flop mudar várias vezes no mesmo pulso.
- Responder à **borda** garante **uma mudança por pulso**.
- **Mestre-escravo:** mestre (JK) + escravo (RS com clock) com clock invertido.
- Hoje: flip-flops **disparados por borda**; triângulo (>) no símbolo.

---

## 📚 Para saber mais

Leituras recomendadas (procure **flip-flop mestre-escravo** e **disparo por borda**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.4](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-4-flip-flop-jk) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.6 — Flip-flops T e D →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-6-flip-flops-t-e-d)
