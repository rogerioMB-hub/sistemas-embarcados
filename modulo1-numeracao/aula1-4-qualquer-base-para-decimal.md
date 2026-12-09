---
layout: default
title: "1.4 — De qualquer base para o decimal"
---

# 1.4 — De qualquer base para o decimal

> ⏱️ **Tempo estimado:** 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Relembrando a forma polinomial → 3. Base 2 → 4. Bases 8, 16 e n → 5. Fechando o ciclo → 6. Vídeos → 7. Pratique → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- converter números das bases **2**, **8** e **16** para o decimal;
- generalizar o método para **qualquer base n**;
- conferir uma conversão fazendo o caminho de ida e de volta.

---

## 💡 Conceito

Lembra da **forma polinomial** da aula 1.1?

```
3752₁₀ = 3·10³ + 7·10² + 5·10¹ + 2·10⁰
```

Para converter um número de **qualquer base** para o decimal, fazemos exatamente isso, só trocando o 10 pela base do número. Depois, é só fazer as contas.

**Passo a passo:**

1. numere as posições da **direita para a esquerda**, começando em **zero**;
2. calcule o **peso** de cada posição: base elevada à posição;
3. multiplique cada algarismo pelo seu peso;
4. **some** tudo.

### Base 2

Converter **101101₂**:

| Posição | 5 | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|---|
| Peso | 2⁵ = 32 | 2⁴ = 16 | 2³ = 8 | 2² = 4 | 2¹ = 2 | 2⁰ = 1 |
| Bit | 1 | 0 | 1 | 1 | 0 | 1 |
| Produto | 32 | 0 | 8 | 4 | 0 | 1 |

32 + 8 + 4 + 1 = **45₁₀**

![Os bits 1, 0, 1, 1, 0, 1 com os pesos 32, 16, 8, 4, 2 e 1; somando os pesos onde o bit vale 1: 32 + 8 + 4 + 1 = 45](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo1/pesos-binario.svg)

> No binário fica ainda mais simples: **some os pesos onde o bit é 1**.

### Base 8

Converter **55₈**:

```
55₈ = 5·8¹ + 5·8⁰ = 40 + 5 = 45₁₀
```

### Base 16

Converter **2D₁₆** (lembre: D = 13):

```
2D₁₆ = 2·16¹ + 13·16⁰ = 32 + 13 = 45₁₀
```

### Base n

Converter **1200₃**:

```
1200₃ = 1·3³ + 2·3² + 0·3¹ + 0·3⁰ = 27 + 18 + 0 + 0 = 45₁₀
```

### Fechando o ciclo

Repare que todos os resultados deram **45**. São os mesmos números da aula 1.3, agora no caminho de volta:

```
           divisões sucessivas (1.3)
   45₁₀  ─────────────────────────►  101101₂ · 55₈ · 2D₁₆ · 1200₃
         ◄─────────────────────────
             forma polinomial (1.4)
```

Essa é a melhor forma de **conferir** uma conversão: faça a ida, depois a volta. Se voltar ao número original, está certo.

---

## 🎬 Vídeos

- 🎬 [Sistemas de numeração (2#6): conversão de qualquer base para o sistema decimal](https://youtu.be/oozUWq7uWe8) — 14 min
- 🎬 [Sistemas de numeração (5#6): uso de planilhas na conversão de qualquer sistema para o decimal](https://youtu.be/bOrNGpmgJPw) — 9 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Conversor de bases](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/conversor-bases.html), escolha **base 2 → decimal**, digite 101101 e acompanhe a tabela de pesos. Depois teste com números em octal e hexa.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Converta para decimal: **a)** 1011₂ **b)** 11111111₂ **c)** 10000000₂

**2.** Converta para decimal: **a)** 17₈ **b)** 377₈

🟡 **Aplicando**

**3.** Converta para decimal: **a)** 1F₁₆ **b)** FF₁₆ **c)** 100₁₆

**4.** Converta 243₅ para decimal.

🔴 **Desafio**

**5.** Escolha um número entre 50 e 200. Converta para binário (aula 1.3) e depois volte para o decimal. Deu certo?

**6.** Qual é o maior número que cabe em **8 bits**? E em hexa, quantos algarismos ele ocupa?

---

## 📌 Resumo

- **Base n → decimal:** forma polinomial — some **algarismo × baseᵖᵒˢⁱᶜᵃᵒ**.
- No binário: some os pesos onde o bit vale 1.
- Conversões se conferem fazendo **ida e volta**.

**Fim do Módulo 1.** No próximo módulo, esses bits vão passar por **portas lógicas**.

---

## 📚 Para saber mais

Leituras recomendadas (procure o capítulo sobre **sistemas de numeração**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 1.3](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-3-conversao-entre-bases) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/)
