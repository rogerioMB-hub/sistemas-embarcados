---
layout: default
title: "1.3 — Conversão entre bases"
---

# 1.3 — Conversão entre bases

> ⏱️ **Tempo estimado:** 40 minutos (pode ser dividida em duas sessões: divisões sucessivas / atalho por agrupamento)
>
> 📋 **Roteiro:** 1. Objetivos → 2. Divisões sucessivas (base 2, 8, 16, n) → 3. Atalho: agrupamento de bits → 4. Vídeos → 5. Pratique → 6. Exercícios → 7. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- converter um número **decimal** para a **base 2**, a **base 8** e a **base 16** por divisões sucessivas;
- generalizar o método para **qualquer base n**;
- converter rapidamente entre **binário ↔ octal** e **binário ↔ hexadecimal** por agrupamento de bits.

---

## 💡 Conceito

### Divisões sucessivas

Para levar um número decimal para outra base:

1. divida o número pela base;
2. anote o **resto**;
3. divida o **quociente** novamente pela base;
4. repita até o quociente ser **zero**;
5. leia os restos **de baixo para cima**.

O último resto obtido é o algarismo **mais à esquerda** do resultado.

### Base 2

Converter **45₁₀** para binário:

| Divisão | Quociente | Resto |
|---|---|---|
| 45 ÷ 2 | 22 | **1** |
| 22 ÷ 2 | 11 | **0** |
| 11 ÷ 2 | 5 | **1** |
| 5 ÷ 2 | 2 | **1** |
| 2 ÷ 2 | 1 | **0** |
| 1 ÷ 2 | 0 | **1** ↑ |

Lendo de baixo para cima: **45₁₀ = 101101₂**

> Em binário o resto só pode ser 0 ou 1, ou seja: número par → resto 0; ímpar → resto 1.

![Divisões sucessivas de 45 por 2, com os restos 1, 0, 1, 1, 0, 1 e uma seta indicando a leitura de baixo para cima: 101101](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo1/divisoes-sucessivas.svg)

### Base 8

O mesmo método, dividindo por 8:

| Divisão | Quociente | Resto |
|---|---|---|
| 45 ÷ 8 | 5 | **5** |
| 5 ÷ 8 | 0 | **5** ↑ |

**45₁₀ = 55₈**

### Base 16

Dividindo por 16. Atenção: restos de 10 a 15 viram letras.

| Divisão | Quociente | Resto |
|---|---|---|
| 45 ÷ 16 | 2 | **13 → D** |
| 2 ÷ 16 | 0 | **2** ↑ |

**45₁₀ = 2D₁₆**

### Generalizando: base n

O método é **sempre o mesmo**: só muda o divisor. Por exemplo, 45₁₀ na base 3:

| Divisão | Quociente | Resto |
|---|---|---|
| 45 ÷ 3 | 15 | **0** |
| 15 ÷ 3 | 5 | **0** |
| 5 ÷ 3 | 1 | **2** |
| 1 ÷ 3 | 0 | **1** ↑ |

**45₁₀ = 1200₃**

Os restos são sempre **menores que a base**. Por isso eles são exatamente os símbolos que a base possui.

### Atalho: binário ↔ octal e binário ↔ hexa

Como 8 = 2³ e 16 = 2⁴:

- **1 algarismo octal = 3 bits**
- **1 algarismo hexa = 4 bits**

Basta agrupar os bits **a partir da direita** (completando com zeros à esquerda, se faltar):

```
Binário → octal (grupos de 3)        Binário → hexa (grupos de 4)

  101 101                              0010 1101
   5   5     →  55₈                     2    D    →  2D₁₆
```

![101101 separado em grupos de 3 bits vira 55 em octal; completado como 00101101 e separado em grupos de 4 bits vira 2D em hexadecimal](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo1/agrupamento-bits.svg)

O caminho inverso também funciona: troque cada algarismo octal por 3 bits, ou cada algarismo hexa por 4 bits.

```
3F₁₆  →  3 = 0011   F = 1111   →  00111111₂ = 111111₂
```

| Hexa | Bits | Hexa | Bits |
|---|---|---|---|
| 0 | 0000 | 8 | 1000 |
| 1 | 0001 | 9 | 1001 |
| 2 | 0010 | A | 1010 |
| 3 | 0011 | B | 1011 |
| 4 | 0100 | C | 1100 |
| 5 | 0101 | D | 1101 |
| 6 | 0110 | E | 1110 |
| 7 | 0111 | F | 1111 |

É por isso que o hexadecimal aparece tanto em sistemas embarcados: endereços de memória e registradores são escritos em hexa porque é um jeito curto de escrever bits.

---

## 🎬 Vídeos

- 🎬 [Sistemas de numeração (3#6): conversão do sistema decimal para sistemas de base qualquer](https://youtu.be/faXwjHwmtI8) — 10 min
- 🎬 [Sistemas de numeração (4#6): conversão rápida entre sistemas binário-hexadecimal e binário-octal](https://youtu.be/7lIRMD2Q-to) — 13 min
- 🎬 [Sistemas de numeração (6#6): uso de planilhas para converter do sistema decimal para base qualquer](https://youtu.be/7BJs387XZ2o) — 11 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Conversor de bases](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/conversor-bases.html), escolha **decimal → base 2** e acompanhe a tabela de divisões. Depois repita com as bases 8, 16 e 3.

**Dica:** resolva primeiro no caderno e use a ferramenta só para conferir.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Converta para binário: **a)** 13 **b)** 64 **c)** 100 **d)** 255

**2.** Converta para octal: **a)** 30 **b)** 100 **c)** 511

🟡 **Aplicando**

**3.** Converta para hexadecimal: **a)** 31 **b)** 200 **c)** 255

**4.** Converta 50₁₀ para a base 5.

**5.** Agrupando bits, converta 11010110₂ para octal e para hexadecimal.

🔴 **Desafio**

**6.** Converta para binário: **a)** A7₁₆ **b)** 63₈

**7.** Por que 255₁₀ fica tão "redondo" em binário e em hexa?

---

## 📌 Resumo

- **Decimal → base n:** divisões sucessivas por n; restos lidos de **baixo para cima**.
- Restos de 10 a 15 na base 16 viram **A a F**.
- **Binário ↔ octal:** grupos de **3 bits**. **Binário ↔ hexa:** grupos de **4 bits**, sempre a partir da direita.

---

## 📚 Para saber mais

Leituras recomendadas (procure o capítulo sobre **sistemas de numeração**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 1.2](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-2-bases-2-8-16) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 1.4 — De qualquer base para o decimal →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-4-qualquer-base-para-decimal)
