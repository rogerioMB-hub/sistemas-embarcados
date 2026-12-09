---
layout: default
title: "2.3 — Da equação para a tabela verdade"
---

# 2.3 — Da equação para a tabela verdade

> ⏱️ **Tempo estimado:** 30 a 40 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. A tabela serve para qualquer circuito → 3. Quantas linhas? → 4. Ordem de cálculo → 5. Passo a passo → 6. Vídeo → 7. Exemplo → 8. Pratique → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- calcular **quantas linhas** tem uma tabela verdade;
- preencher as colunas de entrada em ordem;
- obter a tabela verdade de **qualquer equação**, calculando por partes.

---

## 💡 Conceito

### A tabela verdade serve para qualquer circuito

Na aula 2.2 você viu a tabela verdade das portas E, OU e NÃO. Mas a tabela verdade **não é só dessas portas**.

> A tabela verdade serve para **qualquer circuito combinacional**: ela lista **todas** as combinações de entrada e mostra a saída de cada uma.

### Quantas linhas?

Cada variável tem 2 valores. Com **n** variáveis, há **2ⁿ** combinações:

| Variáveis | Linhas |
|:-:|:-:|
| 1 | 2¹ = 2 |
| 2 | 2² = 4 |
| 3 | 2³ = 8 |
| 4 | 2⁴ = 16 |

### Preenchendo as entradas

Escreva as linhas **contando em binário**, de 0 até 2ⁿ − 1 (lembra do Módulo 1?). Com três variáveis:

| # | A | B | C |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 |
| 1 | 0 | 0 | 1 |
| 2 | 0 | 1 | 0 |
| 3 | 0 | 1 | 1 |
| 4 | 1 | 0 | 0 |
| 5 | 1 | 0 | 1 |
| 6 | 1 | 1 | 0 |
| 7 | 1 | 1 | 1 |

Truque: a última coluna alterna 0, 1, 0, 1...; a do meio, de 2 em 2; a primeira, de 4 em 4.

### Ordem de cálculo

Numa equação, as operações são feitas nesta ordem:

1. **parênteses** — e uma **barra sobre um grupo** funciona como parênteses: primeiro calcule o que está embaixo dela
2. **NÃO** (barra)
3. **E** (·)
4. **OU** (+)

### Passo a passo

Para não errar, crie **uma coluna para cada parte** da equação, na ordem de cálculo. Só no final calcule a saída **S**.

Exemplo: S = A·B + <span class="ov">C</span>

Partes: **A·B** e **<span class="ov">C</span>**. Depois, S = (A·B) + (<span class="ov">C</span>).

| # | A | B | C | A·B | <span class="ov">C</span> | **S** |
|:-:|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 | 1 | **1** |
| 1 | 0 | 0 | 1 | 0 | 0 | **0** |
| 2 | 0 | 1 | 0 | 0 | 1 | **1** |
| 3 | 0 | 1 | 1 | 0 | 0 | **0** |
| 4 | 1 | 0 | 0 | 0 | 1 | **1** |
| 5 | 1 | 0 | 1 | 0 | 0 | **0** |
| 6 | 1 | 1 | 0 | 1 | 1 | **1** |
| 7 | 1 | 1 | 1 | 1 | 0 | **1** |

Como a coluna **S** é um OU, ela vale 1 sempre que **A·B** ou **<span class="ov">C</span>** for 1.

---

## 🎬 Vídeos

- 🎬 [Lógica combinatória: obtendo tabela verdade a partir de equação lógica](https://youtu.be/yRWL_Eg2ghU) — 16 min
- 🎬 [Aula sobre dúvidas #03: de uma situação problema para a tabela verdade](https://youtu.be/vczWMybMCYU) — 13 min *(complemento: como sair de uma situação real e chegar à tabela)*

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Obtenha a tabela verdade de S = <span class="ov">A + B</span> (a barra cobre **A + B inteiro**).

**Passo 1 — Variáveis:** A e B → 2² = 4 linhas.

**Passo 2 — Partes:** primeiro **A + B** (está sob a barra); depois inverte tudo.

| A | B | A + B | **S** = <span class="ov">A + B</span> |
|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | **1** |
| 0 | 1 | 1 | **0** |
| 1 | 0 | 1 | **0** |
| 1 | 1 | 1 | **0** |

**Passo 3 — Ler o resultado:** a saída só é 1 quando **as duas entradas são 0**.

> ⚠️ Cuidado: <span class="ov">A + B</span> (barra sobre tudo) **é diferente** de <span class="ov">A</span> + <span class="ov">B</span> (uma barra em cada letra). Faça a tabela das duas e compare!

---

## 🧰 Pratique

No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html):

1. Digite `A.B + C'` e marque **Mostrar colunas intermediárias**. Compare com a tabela desta aula.
2. Digite `(A+B)'` e depois `A'+B'`. As tabelas são iguais?

**Dica:** resolva primeiro no caderno. Use a ferramenta só para conferir.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Quantas linhas tem a tabela verdade de uma equação com 4 variáveis?

**2.** Escreva as colunas de entrada (A, B, C) de uma tabela com 3 variáveis.

🟡 **Aplicando**

**3.** Monte a tabela verdade de: **a)** S = A + B·C **b)** S = <span class="ov">A</span>·B **c)** S = (A + B)·C

**4.** Monte as tabelas de S = <span class="ov">A·B</span> e de S = <span class="ov">A</span>·<span class="ov">B</span>. São iguais? Em que linhas diferem?

🔴 **Desafio**

**5.** Monte a tabela de S = A·<span class="ov">B</span> + <span class="ov">A</span>·B. Em palavras, quando a saída vale 1?

**6.** Uma equação tem 5 variáveis. Quantas linhas tem a tabela? Por que fazer essa tabela à mão é trabalhoso?

---

## 📌 Resumo

- A tabela verdade vale para **qualquer** circuito combinacional.
- **n** variáveis → **2ⁿ** linhas, preenchidas contando em binário.
- Ordem: **parênteses → NÃO → E → OU**.
- Crie **uma coluna por parte** da equação e calcule S por último.

---

## 📚 Para saber mais

Leituras recomendadas (procure **expressões booleanas e tabela verdade**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.2](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-2-portas-e-ou-nao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 2.4 — Do circuito para a equação (e vice-versa) →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-4-circuito-e-equacao)
