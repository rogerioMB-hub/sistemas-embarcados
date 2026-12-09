---
layout: default
title: "1.1 — O sistema decimal e a formação de um número"
---

# 1.1 — O sistema decimal e a formação de um número

> ⏱️ **Tempo estimado:** 25 a 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Símbolos e base → 3. Posição e peso → 4. Forma polinomial → 5. Vídeo → 6. Exemplo → 7. Pratique → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar o que é a **base** de um sistema de numeração;
- identificar a **posição** e o **peso** de cada algarismo num número;
- escrever qualquer número decimal como uma **soma de potências de 10**.

---

## 💡 Conceito

Usamos o sistema decimal todos os dias e quase nunca pensamos nele. Mas ele tem regras bem definidas, e são essas regras que vão nos permitir entender o binário, o octal e o hexadecimal.

### Símbolos

O sistema decimal usa **10 símbolos** (algarismos):

```
0  1  2  3  4  5  6  7  8  9
```

Por ter 10 símbolos, dizemos que ele é um sistema de **base 10**.

> A **base** de um sistema de numeração é a quantidade de símbolos que ele usa.

### Posição e peso

O mesmo algarismo vale coisas diferentes dependendo de **onde** ele está.
No número **3752**, o algarismo 7 não vale "sete": vale **setecentos**.

Cada posição tem um **peso**, que é uma potência da base:

| Posição | 3 | 2 | 1 | 0 |
|---|---|---|---|---|
| Peso | 10³ = 1000 | 10² = 100 | 10¹ = 10 | 10⁰ = 1 |
| Algarismo | **3** | **7** | **5** | **2** |
| Vale | 3000 | 700 | 50 | 2 |

As posições são contadas **da direita para a esquerda, começando em zero**.

![O número 3752 em quatro caixas: cada algarismo multiplicado pelo peso da sua posição (1000, 100, 10 e 1) dá 3000, 700, 50 e 2, que somados resultam 3752](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo1/pesos-decimal.svg)

### A forma polinomial

Juntando tudo:

```
3752 = 3·10³ + 7·10² + 5·10¹ + 2·10⁰
     = 3000  + 700   + 50    + 2
```

Essa escrita é chamada de **forma polinomial** (ou expansão posicional). Guarde bem esta ideia: **ela vale para qualquer base**. É ela que vamos usar nas próximas aulas.

---

## 🎬 Vídeo

🎬 [Sistemas de numeração (1#6): o sistema decimal e formação de numerais](https://youtu.be/71VUgjdIS8U) — 8 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Escreva **40 916** na forma polinomial.

| Posição | 4 | 3 | 2 | 1 | 0 |
|---|---|---|---|---|---|
| Algarismo | 4 | 0 | 9 | 1 | 6 |

```
40916 = 4·10⁴ + 0·10³ + 9·10² + 1·10¹ + 6·10⁰
      = 40000 + 0     + 900   + 10    + 6
```

Repare: o **zero** não acrescenta nada à soma, mas **ocupa a posição**. Sem ele, o 4 cairia para a posição 3 e o número viraria 4916.

---

## 🧰 Pratique

Abra o [🧰 Conversor de bases](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/conversor-bases.html), escolha **base 10 → base 10** e digite alguns números. A ferramenta mostra a tabela de posições e pesos de cada um.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quantos símbolos tem o sistema decimal? Por que ele se chama "base 10"?

**2.** No número 8 205, qual é o **peso** da posição do algarismo 2? Quanto ele **vale**?

🟡 **Aplicando**

**3.** Escreva na forma polinomial: **a)** 507 **b)** 6 030 **c)** 91 284

**4.** Que número é este? `2·10³ + 0·10² + 4·10¹ + 9·10⁰`

🔴 **Desafio**

**5.** Por que o zero é importante, mesmo sem acrescentar nada à soma?

---

## 📌 Resumo

- **Base** = quantidade de símbolos do sistema. O decimal tem base 10.
- Cada **posição** tem um **peso** = base elevada ao número da posição.
- Posições contadas da direita para a esquerda, a partir de **zero**.
- Todo número pode ser escrito como **soma de algarismo × peso** (forma polinomial).

---

## 📚 Para saber mais

Leituras recomendadas (procure o capítulo sobre **sistemas de numeração**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 1.2 — As bases 2, 8 e 16 →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-2-bases-2-8-16)
