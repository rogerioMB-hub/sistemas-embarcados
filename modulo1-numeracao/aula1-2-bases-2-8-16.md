---
layout: default
title: "1.2 — As bases 2, 8 e 16"
---

# 1.2 — As bases 2, 8 e 16

> ⏱️ **Tempo estimado:** 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Binário → 3. Octal → 4. Hexadecimal → 5. Indicando a base → 6. Contando nas quatro bases → 7. Vídeos → 8. Pratique → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- listar os símbolos dos sistemas **binário**, **octal** e **hexadecimal**;
- contar de 0 a 16 nas quatro bases;
- indicar a base de um número usando **índice**;
- explicar por que sistemas digitais usam o binário.

---

## 💡 Conceito

Na aula anterior vimos que a **base** é a quantidade de símbolos. Mudando a base, mudam os símbolos e os pesos, mas **as regras continuam as mesmas**.

### Base 2 — binário

Símbolos: `0 1`

Cada algarismo binário é chamado de **bit** (*binary digit*).
Pesos: 2⁰ = 1, 2¹ = 2, 2² = 4, 2³ = 8, 2⁴ = 16, ...

**Por que binário?** Um circuito digital distingue com segurança só **dois estados**: há tensão ou não há; o LED está aceso ou apagado; a chave está fechada ou aberta. Por isso toda informação dentro de um microcontrolador é guardada em bits.

### Base 8 — octal

Símbolos: `0 1 2 3 4 5 6 7`
Pesos: 8⁰ = 1, 8¹ = 8, 8² = 64, ...

### Base 16 — hexadecimal

Precisamos de 16 símbolos, mas só temos 10 algarismos. A solução é usar letras:

```
0 1 2 3 4 5 6 7 8 9 A B C D E F
```

| Letra | A | B | C | D | E | F |
|---|---|---|---|---|---|---|
| Vale | 10 | 11 | 12 | 13 | 14 | 15 |

Pesos: 16⁰ = 1, 16¹ = 16, 16² = 256, ...

**Por que hexadecimal?** Números binários ficam longos muito rápido. O hexadecimal é uma forma **curta** de escrever binário: cada algarismo hexa representa exatamente 4 bits. Você vai ver isso de perto na aula 1.3.

![Quatro linhas de caixinhas com os símbolos de cada base: base 2 tem 0 e 1; base 8 tem 0 a 7; base 10 tem 0 a 9; base 16 tem 0 a 9 e as letras A a F](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo1/simbolos-bases.svg)

### Indicando a base

O número `10` vale dez em decimal, dois em binário, oito em octal e dezesseis em hexa. Para não haver confusão, indicamos a base com um **índice**:

```
10₁₀   10₂   10₈   10₁₆
```

### Contando nas quatro bases

Quando os símbolos acabam, a posição volta a zero e "vai um" para a posição seguinte — exatamente como no decimal, ao passar de 9 para 10.

| Decimal | Binário | Octal | Hexa |
|---|---|---|---|
| 0 | 0 | 0 | 0 |
| 1 | 1 | 1 | 1 |
| 2 | **10** | 2 | 2 |
| 3 | 11 | 3 | 3 |
| 4 | **100** | 4 | 4 |
| 5 | 101 | 5 | 5 |
| 6 | 110 | 6 | 6 |
| 7 | 111 | 7 | 7 |
| 8 | **1000** | **10** | 8 |
| 9 | 1001 | 11 | 9 |
| 10 | 1010 | 12 | A |
| 11 | 1011 | 13 | B |
| 12 | 1100 | 14 | C |
| 13 | 1101 | 15 | D |
| 14 | 1110 | 16 | E |
| 15 | 1111 | 17 | F |
| 16 | **10000** | 20 | **10** |

Os números em negrito mostram onde cada base "vira" para uma nova posição.

---

## 🎬 Vídeos

Os vídeos abaixo são das aulas seguintes, mas a introdução de cada um apresenta as bases:

- 🎬 [Sistemas de numeração (2#6): conversão de qualquer base para o sistema decimal](https://youtu.be/oozUWq7uWe8) — 14 min · *até 1:40 o vídeo fala das bases em geral; depois foca no binário*
- 🎬 [Sistemas de numeração (3#6): conversão do sistema decimal para sistemas de base qualquer](https://youtu.be/faXwjHwmtI8) — 10 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Conversor de bases](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/conversor-bases.html), digite os números de 0 a 16 em decimal e veja como aparecem em binário, octal e hexa. Confira com a tabela acima.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quais são os símbolos de cada base: 2, 8 e 16?

**2.** Por que o hexadecimal precisa de letras?

**3.** Quanto vale a letra C em hexadecimal? E a letra F?

🟡 **Aplicando**

**4.** Continue a contagem em binário: `1100, 1101, 1110, 1111, ____, ____`

**5.** Continue a contagem em hexa: `18, 19, ____, ____, ____`

🔴 **Desafio**

**6.** O número `19` pode ser binário? E octal? Justifique.

**7.** Por que os sistemas digitais trabalham com o binário?

---

## 📌 Resumo

- **Binário (base 2):** 0 e 1. Cada algarismo é um **bit**.
- **Octal (base 8):** 0 a 7.
- **Hexadecimal (base 16):** 0 a 9 e A a F (A = 10 … F = 15).
- A base é indicada por **índice**: 1010₂, 17₈, 2F₁₆.
- Em qualquer base, quando os símbolos acabam, a posição volta a zero e "vai um".

---

## 📚 Para saber mais

Leituras recomendadas (procure o capítulo sobre **sistemas de numeração**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 1.1](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-1-sistema-decimal) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 1.3 — Conversão entre bases →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-3-conversao-entre-bases)
