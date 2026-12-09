---
layout: default
title: "2.5 — Da tabela verdade para a equação"
---

# 2.5 — Da tabela verdade para a equação

> ⏱️ **Tempo estimado:** 30 a 40 minutos
>
> 📋 **Roteiro:** 1. Objetivos → 2. Por que este caminho importa → 3. Os três passos → 4. Exemplo resolvido → 5. Vídeo → 6. Pratique → 7. Exercícios → 8. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- montar a tabela verdade a partir de uma **situação real**;
- escrever a equação de qualquer tabela verdade pelo método da **soma de produtos**;
- conferir a equação obtida.

---

## 💡 Conceito

### Por que este caminho importa

Na prática, o projeto de um circuito começa por uma **situação**: "a bomba deve ligar quando...". Dessa situação tiramos a **tabela verdade**. E da tabela precisamos chegar à **equação**, para depois desenhar o circuito.

```
situação  →  tabela verdade  →  equação  →  circuito
```

### Os três passos da soma de produtos

1. **Separe** as linhas em que a saída **S = 1**.
2. Em cada uma dessas linhas, escreva um **termo E** (produto) com **todas** as variáveis:
   - a variável que vale **1** entra **normal**;
   - a variável que vale **0** entra **barrada**.
3. **Junte** os termos com **OU** (+).

Por que funciona? Cada termo E vale 1 **só naquela linha**. Juntando com OU, a saída vale 1 exatamente nas linhas escolhidas.

---

## ✏️ Exemplo resolvido

**Situação:** um tanque tem **três sensores de nível** (A, B e C). Por segurança, a bomba de esvaziamento liga (S = 1) quando **pelo menos dois** sensores indicam nível alto.

**Passo 0 — Tabela verdade** (marque S = 1 onde há dois ou mais sensores em 1):

| # | A | B | C | S | termo |
|:-:|:-:|:-:|:-:|:-:|:-:|
| 0 | 0 | 0 | 0 | 0 | |
| 1 | 0 | 0 | 1 | 0 | |
| 2 | 0 | 1 | 0 | 0 | |
| 3 | 0 | 1 | 1 | **1** | <span class="ov">A</span>·B·C |
| 4 | 1 | 0 | 0 | 0 | |
| 5 | 1 | 0 | 1 | **1** | A·<span class="ov">B</span>·C |
| 6 | 1 | 1 | 0 | **1** | A·B·<span class="ov">C</span> |
| 7 | 1 | 1 | 1 | **1** | A·B·C |

**Passo 1 — Linhas com S = 1:** 3, 5, 6 e 7.

**Passo 2 — Um termo por linha.** Na linha 3, A = 0 (entra barrado), B = 1 e C = 1 → <span class="ov">A</span>·B·C. As outras estão na tabela.

**Passo 3 — Juntar com OU:**

S = <span class="ov">A</span>·B·C + A·<span class="ov">B</span>·C + A·B·<span class="ov">C</span> + A·B·C

**Conferindo:** na linha 3, o termo <span class="ov">A</span>·B·C vale 1·1·1 = 1, então S = 1. ✔️ Na linha 1 (0, 0, 1), todos os termos valem 0, então S = 0. ✔️

> 📌 Esta equação está **correta**, mas **não está simplificada**: tem 4 termos de 3 variáveis cada. Nas aulas 2.6 a 2.8 e nos Mapas de Karnaugh vamos aprender a deixá-la menor — o que significa um circuito com menos portas.

---

## 🎬 Vídeo

🎬 [Lógica combinatória: equação lógica a partir de tabela verdade](https://youtu.be/uImBpgFBylY) — 12 min

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## 🧰 Pratique

No [🧰 Gerador de tabela verdade](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/gerador-tabela-verdade.html), abra a aba **Tabela → Equação**:

1. Escolha 3 variáveis e marque S = 1 nas linhas 3, 5, 6 e 7. Compare com o exemplo.
2. Clique em **Conferir no modo Equação → Tabela** e veja se a tabela volta igual.

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Na linha A = 1, B = 0, C = 1, qual é o termo E correspondente?

**2.** Escreva a soma de produtos da tabela:

| A | B | S |
|:-:|:-:|:-:|
| 0 | 0 | 0 |
| 0 | 1 | 1 |
| 1 | 0 | 1 |
| 1 | 1 | 0 |

🟡 **Aplicando**

**3.** Um portão automático abre (S = 1) quando o **controle** (C) é apertado **ou** quando o **sensor de veículo** (V) detecta um carro, mas **nunca** se o **sensor de obstáculo** (O) estiver acionado. Monte a tabela verdade (3 variáveis) e escreva a soma de produtos.

**4.** Escreva a soma de produtos de uma tabela de 3 variáveis em que S = 1 **somente** nas linhas 0 e 7.

🔴 **Desafio**

**5.** Uma tabela de 3 variáveis tem S = 1 em **7 das 8 linhas**. Quantos termos terá a soma de produtos? Pense numa forma mais curta de escrever essa equação.

---

## 📌 Resumo

- **Soma de produtos:** um termo E para cada linha com **S = 1**, juntos por **OU**.
- No termo: variável em **1** entra normal; variável em **0** entra **barrada**.
- A equação obtida é correta, mas geralmente **não é a menor**: ela ainda pode ser simplificada.

---

## 📚 Para saber mais

Leituras recomendadas (procure **expressões a partir da tabela verdade** ou **soma de produtos**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 2.4](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-4-circuito-e-equacao) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Extra: 2.5 — Simulando circuitos](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-5-extra-simulando-circuitos) · [Próxima: 2.6 — Postulados →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo2-combinacional/aula2-6-postulados)
