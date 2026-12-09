---
layout: default
title: "3.4 — Flip-flop JK (com Preset e Clear)"
---

# 3.4 — Flip-flop JK (com Preset e Clear)

> ⏱️ **Tempo estimado:** 35 minutos (pode ser dividida em duas sessões: JK / Preset e Clear)
>
> 📋 **Roteiro:** 1. Objetivos → 2. O problema do RS → 3. A ideia do JK → 4. Tabela → 5. Preset e Clear → 6. Vídeos → 7. Exemplo → 8. Pratique → 9. Exercícios → 10. Resumo

---

## 🎯 Objetivos

Ao final desta aula você será capaz de:

- explicar como o JK é construído a partir do **RS com clock**;
- usar a tabela do JK, incluindo a **inversão** (J = K = 1);
- usar as entradas **Preset** e **Clear**.

---

## 💡 Conceito

### O problema do RS

No RS, a combinação S = R = 1 é **proibida**. Num circuito real, é difícil garantir que ela nunca aconteça. O flip-flop **JK** resolve isso.

### A ideia do JK: realimentação em volta do bloco RS

Pegamos o **bloco RS com clock** (aula 3.3) e colocamos uma porta **E** na frente de cada entrada:

- **J** só chega ao S junto com **Q̄** → só consegue setar se Q estiver em 0;
- **K** só chega ao R junto com **Q** → só consegue resetar se Q estiver em 1.

![O flip-flop JK: J passa por uma porta E junto com Q barrado e vai para S do bloco RS com clock; K passa por uma porta E junto com Q e vai para R; as saídas voltam para essas portas](https://rogeriomb-hub.github.io/sistemas-embarcados/assets/img/modulo3/jk-realimentacao.svg)

Resultado: **S e R nunca ficam em 1 ao mesmo tempo**, porque Q e Q̄ são sempre opostos.

### Tabela do JK

| J | K | Q depois do clock | O que faz |
|:-:|:-:|:-:|---|
| 0 | 0 | Q (anterior) | **memória** |
| 1 | 0 | 1 | **seta** |
| 0 | 1 | 0 | **reseta** |
| 1 | 1 | <span class="ov">Q</span> (anterior) | **inverte** |

> 🔑 Onde o RS tinha o estado proibido, o JK **inverte** a saída: se Q era 0, vai para 1; se era 1, vai para 0.

**Por que inverte?** Com J = K = 1: se Q = 0, só a porta do J deixa passar (Q̄ = 1) → seta. Se Q = 1, só a porta do K deixa passar → reseta. Nos dois casos, Q troca de valor.

### Preset e Clear

Em contadores e registradores, muitas vezes precisamos **começar** de um valor conhecido (carregar um valor inicial, o *preload*). Para isso, o JK ganha duas entradas extras:

| Entrada | O que faz | Ativa em |
|---|---|---|
| **Preset** (<span class="ov">PR</span>) | força **Q = 1** | **0** |
| **Clear** (<span class="ov">CL</span>) | força **Q = 0** | **0** |

Elas agem **na hora**, sem esperar o clock e sem olhar J e K. Por isso são chamadas de entradas **assíncronas**.

- Para o JK funcionar normalmente: **Preset = 1 e Clear = 1**.
- ⚠️ **Nunca** coloque Preset e Clear em 0 ao mesmo tempo: as saídas ficam indefinidas.

---

## 🎬 Vídeos

- 🎬 Lógica sequencial: FFs JK (14 min) — trechos:
  - [1:37 — construção: realimentação sobre o RS](https://youtu.be/kCkSyYOYb38?t=97)
  - [4:11 — a tabela, passo a passo](https://youtu.be/kCkSyYOYb38?t=251)
  - [9:15 — J = K = 1: em vez de proibido, inverte](https://youtu.be/kCkSyYOYb38?t=555)
  - [11:05 — simulação](https://youtu.be/kCkSyYOYb38?t=665)
- 🎬 Lógica sequencial: FF JK com Preset e Clear (12 min) — trechos:
  - [1:18 — para que servem (preload em contadores)](https://youtu.be/Y4M8TZ0qCbw?t=78)
  - [2:21 — o circuito](https://youtu.be/Y4M8TZ0qCbw?t=141)
  - [3:05 — funcionamento com nível 0](https://youtu.be/Y4M8TZ0qCbw?t=185)
  - [7:17 — condições de uso e o que evitar](https://youtu.be/Y4M8TZ0qCbw?t=437)

💡 Dica: no YouTube você pode pedir um **resumo** do vídeo ou fazer perguntas sobre ele, quando o recurso estiver disponível.

---

## ✏️ Exemplo resolvido

Q começa em 0. Preset = Clear = 1. A cada linha, um pulso de clock:

| Pulso | J | K | Q | Por quê |
|:-:|:-:|:-:|:-:|---|
| 1 | 1 | 0 | **1** | seta |
| 2 | 0 | 0 | **1** | memória |
| 3 | 1 | 1 | **0** | inverte (era 1) |
| 4 | 1 | 1 | **1** | inverte (era 0) |
| 5 | 0 | 1 | **0** | reseta |

Agora, sem dar pulso, colocamos **Preset = 0**: Q vai para **1** na hora.

---

## 🧰 Pratique

No [🧰 Simulador de flip-flops](https://rogeriomb-hub.github.io/sistemas-embarcados/ferramentas/simulador-flip-flops.html?ff=JK), aba **JK**:

1. Reproduza o exemplo e confira o diagrama de tempo.
2. Coloque J = K = 1 e dê 6 pulsos. O que você observa em Q?
3. Teste o Clear: coloque Clear = 0 e dê pulsos. Q muda?

---

## 📝 Exercícios

🟢 **Para começar**

**1.** Que problema do RS o JK resolve?

**2.** O que acontece com Q quando J = K = 1 e chega um pulso de clock?

🟡 **Aplicando**

**3.** Q começa em 1. Preencha Q após cada pulso: (J, K) = (0, 0), (0, 1), (1, 1), (1, 0), (1, 1).

**4.** Por que Preset e Clear são chamadas de entradas **assíncronas**?

🔴 **Desafio**

**5.** Explique, usando as portas E do desenho, por que S e R do bloco interno nunca ficam em 1 ao mesmo tempo.

**6.** Com J = K = 1 o tempo todo, desenhe o diagrama de tempo de 8 pulsos de clock e de Q. O que acontece com a frequência de Q? (Isso será muito útil na aula 3.8!)

---

## 📌 Resumo

- **JK** = bloco RS com clock + **realimentação** de Q e Q̄.
- J = K = 1 → **inverte** (não há estado proibido).
- **Preset** (Q = 1) e **Clear** (Q = 0): ativos em **0**, agem **na hora**. Nunca os dois em 0.

---

## 📚 Para saber mais

Leituras recomendadas (procure **flip-flop JK** e **entradas Preset e Clear**):

- IDOETA, Ivan V.; CAPUANO, Francisco G. **Elementos de eletrônica digital**. São Paulo: Érica.
- TOCCI, Ronald J.; WIDMER, Neal S.; MOSS, Gregory L. **Sistemas digitais: princípios e aplicações**. Pearson.

Referências completas em [REFERENCIAS.md](https://github.com/rogerioMB-hub/sistemas-embarcados/blob/main/REFERENCIAS.md).

---

[← Anterior: 3.3](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-3-rs-com-clock) · [🏠 Início](https://rogeriomb-hub.github.io/sistemas-embarcados/) · [Próxima: 3.5 — Mestre-escravo e borda →](https://rogeriomb-hub.github.io/sistemas-embarcados/modulo3-sequencial/aula3-5-mestre-escravo-e-borda)
