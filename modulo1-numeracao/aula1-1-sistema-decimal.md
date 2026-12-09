---
layout: default
title: "1.1 — O sistema decimal e a formação de um número"
---

# 1.1 — O sistema decimal e a formação de um número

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

1. Quantos símbolos tem o sistema decimal? Por que ele se chama "base 10"?
2. No número 8 205, qual é o **peso** da posição do algarismo 2? Quanto ele **vale**?
3. Escreva na forma polinomial: **a)** 507 **b)** 6 030 **c)** 91 284
4. Que número é este? `2·10³ + 0·10² + 4·10¹ + 9·10⁰`
5. Por que o zero é importante, mesmo sem acrescentar nada à soma?

---

## 📌 Resumo

- **Base** = quantidade de símbolos do sistema. O decimal tem base 10.
- Cada **posição** tem um **peso** = base elevada ao número da posição.
- Posições contadas da direita para a esquerda, a partir de **zero**.
- Todo número pode ser escrito como **soma de algarismo × peso** (forma polinomial).

---

[🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 1.2 — As bases 2, 8 e 16 →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo1-numeracao/aula1-2-bases-2-8-16)
