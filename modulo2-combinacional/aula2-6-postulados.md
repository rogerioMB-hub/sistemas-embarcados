---
layout: default
title: "2.6 — Postulados da álgebra de Boole"
---

# 2.6 — Postulados da álgebra de Boole

> ⏱️ **Tempo estimado:** 30 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Para que servem → 3. Complementação → 4. Adição → 5. Multiplicação → 6. Provando com a tabela → 7. Vídeo → 8. Exercícios → 9. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- listar os **postulados** da complementação, da adição e da multiplicação;
- usar os postulados para **trocar uma expressão por outra menor**;
- **provar** um postulado com a tabela verdade.

---

## 💡 Conceito

### Para que servem

Na aula 2.5 a equação da bomba ficou com 4 termos. Para deixá-la menor, precisamos de **regras** que digam quando duas expressões são iguais. As mais básicas são os **postulados**.

> 📖 No vídeo, os postulados aparecem com o nome de **teoremas de uma variável**.

> Os **postulados** são as regras que **reduzem**: cada um troca uma expressão por outra **mais curta** (às vezes por 0 ou 1).

Eles saem diretamente das tabelas das portas NÃO, OU e E (aula 2.2).

### Postulados da complementação (NÃO)

| Postulado | Em palavras |
|---|---|
| <span class="ov">0</span> = 1 e <span class="ov">1</span> = 0 | inverter troca 0 por 1 |
| <span class="ov"><span class="ov">A</span></span> = A | inverter **duas vezes** volta ao original |

### Postulados da adição (OU)

| Postulado | Em palavras |
|---|---|
| A + 0 = A | OU com 0 **não muda** nada |
| A + 1 = 1 | OU com 1 dá **sempre 1** |
| A + A = A | OU de uma variável com ela mesma é ela mesma |
| A + <span class="ov">A</span> = 1 | uma das duas sempre vale 1 |

### Postulados da multiplicação (E)

| Postulado | Em palavras |
|---|---|
| A · 0 = 0 | E com 0 dá **sempre 0** |
| A · 1 = A | E com 1 **não muda** nada |
| A · A = A | E de uma variável com ela mesma é ela mesma |
| A · <span class="ov">A</span> = 0 | as duas nunca valem 1 ao mesmo tempo |

> ⚠️ Atenção ao **A + A = A** e ao **A + 1 = 1**: na matemática comum daria 2A e A + 1. Na álgebra de Boole só existem 0 e 1!

![Postulados com chaves: A + 1 = 1 é uma chave em paralelo com um fio, sempre passa corrente; A·0 = 0 é uma chave em série com uma chave sempre aberta, nunca passa corrente; A + A barrado = 1 são duas chaves que funcionam ao contrário, em paralelo, e uma sempre está fechada](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo2/postulados-chaves.svg)

### Provando com a tabela verdade

Um postulado vale para **todos** os valores de A. Como A só pode ser 0 ou 1, basta testar as duas linhas.

**Prova de A + <span class="ov">A</span> = 1:**

| A | <span class="ov">A</span> | A + <span class="ov">A</span> |
|:-:|:-:|:-:|
| 0 | 1 | **1** |
| 1 | 0 | **1** |

A última coluna é sempre 1. ✔️ Provado.

---

## 🎬 Vídeo

🎬 Lógica combinatória: teoremas da álgebra booleana — para esta aula:

- [0:26 — regras de uma variável: operações com 0 e 1 e com o complemento, provadas pela tabela verdade](https://youtu.be/8mZhkvgO23w?t=26) (até 8:20)

*(O restante do vídeo é usado nas aulas 2.7 e 2.8.)*

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Simplifique **S = A·1 + B·0**.

1. A·1 = A (postulado da multiplicação)
2. B·0 = 0 (postulado da multiplicação)
3. S = A + 0
4. A + 0 = A (postulado da adição)

**S = A** ✔️

---

## 🧰 Pratique

No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), digite cada postulado como equação e veja a coluna S:

- `A+A'` → deve dar sempre **1**
- `A.A'` → deve dar sempre **0**
- `A''` → deve ser igual à coluna **A**

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Complete: A + 0 = ___ · A · 0 = ___ · A + 1 = ___ · A · 1 = ___

**2.** Prove com a tabela verdade: **a)** A · <span class="ov">A</span> = 0 **b)** A + A = A

🟡 **Aplicando**

**3.** Simplifique usando só postulados: **a)** S = B + B **b)** S = C·<span class="ov">C</span> + D **c)** S = <span class="ov"><span class="ov">A</span></span>·1

🔴 **Desafio**

**4.** Simplifique S = (A + <span class="ov">A</span>)·B + B·0. Diga qual postulado usou em cada passo.

---

## 📌 Resumo

- **Postulados reduzem:** trocam uma expressão por outra menor.
- Complementação: <span class="ov"><span class="ov">A</span></span> = A.
- Adição: A + 0 = A · A + 1 = 1 · A + A = A · A + <span class="ov">A</span> = 1.
- Multiplicação: A·0 = 0 · A·1 = A · A·A = A · A·<span class="ov">A</span> = 0.
- Qualquer postulado pode ser **provado** com a tabela verdade.

---

## 📚 Para saber mais

Leituras recomendadas (procure **álgebra de Boole — postulados**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.5](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-5-tabela-verdade-para-equacao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.7 — Propriedades e identidades →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-7-propriedades-e-identidades)
