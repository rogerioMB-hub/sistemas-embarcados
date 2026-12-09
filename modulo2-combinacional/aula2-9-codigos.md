---
layout: default
title: "2.9 — Códigos e codificadores"
---

# 2.9 — Códigos e codificadores

> ⏱️ **Tempo estimado:** 35 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. O que é um código → 3. BCD 8421 → 4. Excesso-3 → 5. Gray → 6. Codificador decimal → BCD → 7. Vídeo → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar o que é um **código binário**;
- escrever números nos códigos **BCD 8421**, **Excesso-3** e **Gray**;
- montar as equações de um **codificador** decimal → BCD.

---

## 💡 Conceito

### O que é um código

Um **código** é uma **regra combinada** para representar informações com bits. O **código Morse**, com seus pontos e traços, é um exemplo antigo. O binário puro (Módulo 1) também é um código. Mas existem outros, cada um com uma vantagem.

### BCD 8421

**BCD** quer dizer *decimal codificado em binário*. Cada **algarismo decimal** vira **4 bits**, separadamente. Os pesos dos bits são 8, 4, 2 e 1.

Exemplo: o número **47** em BCD:

| Algarismo | 4 | 7 |
|---|---|---|
| BCD | 0100 | 0111 |

47 em BCD = **0100 0111**. (Em binário puro, 47 seria 101111 — é diferente!)

> Os códigos de 1010 a 1111 **não existem** em BCD, porque nenhum algarismo vai além de 9.

**Onde aparece:** displays, relógios, multímetros — tudo que mostra números decimais.

### Excesso-3

Cada algarismo é escrito como **o seu BCD + 3**.

Exemplo: o algarismo 5 → 5 + 3 = 8 → **1000**.

**Vantagem:** é um código **autocomplementar** — trocando todos os bits de um algarismo, obtém-se o código de 9 menos ele (por exemplo, 2 = 0101 → invertendo: 1010 = 7). Isso facilita a **subtração** decimal.

### Código Gray

No código Gray, de um número para o seguinte **só um bit muda**.

Por que isso importa? Imagine um sensor de posição (*encoder*) passando de 3 (0011) para 4 (0100) em binário: **três** bits mudam. Se eles não mudarem exatamente juntos, o circuito pode ler um valor errado por um instante. No Gray, de 3 (0010) para 4 (0110), **só um bit** muda.

### Tabela dos três códigos

| Decimal | BCD 8421 | Excesso-3 | Gray |
|:-:|:-:|:-:|:-:|
| 0 | 0000 | 0011 | 0000 |
| 1 | 0001 | 0100 | 0001 |
| 2 | 0010 | 0101 | 0011 |
| 3 | 0011 | 0110 | 0010 |
| 4 | 0100 | 0111 | 0110 |
| 5 | 0101 | 1000 | 0111 |
| 6 | 0110 | 1001 | 0101 |
| 7 | 0111 | 1010 | 0100 |
| 8 | 1000 | 1011 | 1100 |
| 9 | 1001 | 1100 | 1101 |

> 💡 Você vai encontrar o Gray de novo nos **Mapas de Karnaugh** (aula 2.11): as colunas do mapa seguem a ordem 00, 01, 11, 10 — que é o código Gray de 2 bits!

### Codificador: do teclado para o BCD

Um **codificador** transforma uma informação "comum" num código. Exemplo: um teclado com 10 teclas (T0 a T9) que gera o BCD da tecla apertada (saídas S3 S2 S1 S0, de pesos 8, 4, 2, 1).

![Teclado com dez teclas, T0 a T9, ligado a um codificador decimal para BCD com quatro saídas: S3 de peso 8, S2 de peso 4, S1 de peso 2 e S0 de peso 1. A tecla 6 gera 0110](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/codificador-bcd.svg)

Considerando que só uma tecla é apertada por vez, cada saída é o **OU** das teclas em que aquele bit vale 1:

| Saída (peso) | Vale 1 nas teclas | Equação |
|---|---|---|
| S3 (8) | 8, 9 | S3 = T8 + T9 |
| S2 (4) | 4, 5, 6, 7 | S2 = T4 + T5 + T6 + T7 |
| S1 (2) | 2, 3, 6, 7 | S1 = T2 + T3 + T6 + T7 |
| S0 (1) | 1, 3, 5, 7, 9 | S0 = T1 + T3 + T5 + T7 + T9 |

Cada saída é **uma porta OU**. A tecla T0 não aparece em nenhuma equação: com ela, todas as saídas ficam em 0 (0000).

---

## 🎬 Vídeo

🎬 Lógica combinatória: códigos (parte I) — trechos desta aula:

- [1:23 — o que é um código (exemplo do código Morse)](https://youtu.be/LbjFctXXovI?t=83)
- [4:41 — código BCD](https://youtu.be/LbjFctXXovI?t=281)
- [7:13 — código Excesso-3](https://youtu.be/LbjFctXXovI?t=433)
- [10:27 — código Gray](https://youtu.be/LbjFctXXovI?t=627)

*(O trecho de 14:00 em diante, sobre o display de 7 segmentos, é usado na aula 2.10.)*

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Escreva **259** em BCD.

1. Separe os algarismos: 2 · 5 · 9
2. Converta cada um em 4 bits: 0010 · 0101 · 1001
3. **259 = 0010 0101 1001** (BCD)

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Escreva em BCD: **a)** 36 **b)** 90 **c)** 2025

**2.** Que número decimal é este BCD: 0111 0000 0011?

🟡 **Aplicando**

**3.** Escreva em Excesso-3 os algarismos 0, 4 e 9.

**4.** Na tabela do código Gray, confira que de cada linha para a seguinte **só um bit muda**. Em binário puro isso acontece?

**5.** O código 1011 pode aparecer em BCD? Por quê?

🔴 **Desafio**

**6.** Desenhe o circuito do codificador decimal → BCD (quatro portas OU).

**7.** Pesquise: onde o código Gray é usado na indústria?

---

## 📌 Resumo

- **BCD:** cada algarismo decimal → 4 bits (8421). Códigos 1010 a 1111 não são usados.
- **Excesso-3:** BCD + 3.
- **Gray:** de um número para o seguinte, só **um** bit muda.
- **Codificador:** transforma uma entrada comum (como uma tecla) num código.

---

## 📚 Para saber mais

Leituras recomendadas (procure **códigos binários** e **codificadores**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.8](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-8-simplificacao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.10 — Decodificadores →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-10-decodificadores)
