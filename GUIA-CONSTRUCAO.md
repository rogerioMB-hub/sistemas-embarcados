# Guia de construção — Sistemas Embarcados

Convenções do repositório da disciplina. Leia antes de produzir material novo.

## Princípio central: contato gradual com a programação

- **Módulos 1 a 3:** o aluno **não vê código**. Todo apoio é fechado: vídeos, páginas interativas, planilhas e Wokwi sem microcontrolador.
- **Fim do Módulo 3 (aula 3.5):** primeiro contato com o ESP32 como **caixa-preta**. O projeto vem pronto, o aluno dá play e interage. A aula não comenta o código.
- **Módulo 4 (aula 4.5):** "abrindo a caixa". O primeiro código lido é o do contador da aula 3.5, que o aluno já conhece pelo comportamento.
- Depois: modificar um número, depois uma linha, depois escrever.

## Acessibilidade: estudantes com TDAH e TEA

A turma tem estudantes com TDAH e TEA. O material segue o **Desenho Universal para a Aprendizagem (DUA)** — ver `REFERENCIAS.md` (Sebastián-Heredero, RBEE, 2020) — que pede três coisas: **várias formas de representar** o conteúdo, **várias formas de o aluno responder** e **várias formas de engajar**. Na prática:

**Previsibilidade (estrutura sempre igual)**
- Toda aula tem as mesmas seções, na mesma ordem, com os mesmos ícones (🎯 💡 🎬 ✏️ 🧰 📝 📌).
- Logo abaixo do título: **⏱️ tempo estimado** e **📋 roteiro** (lista curta das etapas da aula), para o aluno saber o que vem.
- Um conceito por aula. Novidade só aparece dentro de algo já conhecido.

**Texto enxuto**
- Frases curtas e diretas. Sem ironia, metáforas ambíguas ou "pegadinhas" (o aluno com TEA tende a ler literalmente).
- Parágrafos de no máximo 3–4 linhas. Termos novos em **negrito** na primeira vez, sempre com definição.
- Destaques em caixas (`>`) só para o que é essencial — se tudo é destaque, nada é.

**Representação visual (desenhos)**
- Todo conceito central tem um **desenho** (SVG próprio, desenhado para o curso) além do texto.
- Toda imagem tem **texto alternativo** descrevendo o que mostra.
- Cores nunca são a única forma de informação (usar também rótulo, forma ou posição). Contraste alto.

**Animações**
- Preferir **passo a passo controlado pelo aluno** (botões "◀ anterior / próximo ▶") em páginas HTML, em vez de GIF em loop.
- Se usar GIF: ele **para sozinho em até 5 s** ou fica numa página própria; e ao lado dele vai a **sequência de quadros estáticos** (WCAG 2.2.2 — ver `REFERENCIAS.md`).
- Nada pisca. Respeitar `prefers-reduced-motion` nas páginas HTML.

**Várias formas de responder**
- Exercícios mistos: calcular, completar tabela, desenhar, escolher, explicar com as próprias palavras.
- Numerar exercícios como texto: `**4.** enunciado` (com linha em branco entre eles). Listas `4.` do Markdown recomeçam em 1 no site.
- Exercícios em **degraus** (do mais simples ao mais difícil), com a indicação 🟢 🟡 🔴.
- Ferramentas 🧰 servem para **conferir** a resposta, dando retorno imediato.

## Referências e fontes

- Preferência: **livros-texto** (Idoeta & Capuano; Tocci) e **artigos** (SciELO, IEEE, periódicos da CAPES, materiais do MEC) — antes de sites.
- Só citar o que foi **efetivamente consultado** e teve os dados verificados.
- O texto das aulas é **escrito com palavras próprias**; citação direta só curta e entre aspas, com a fonte.
- Cada aula termina com uma seção **📚 Para saber mais**, com as referências usadas.
- Lista geral em `REFERENCIAS.md`.

## Estrutura das aulas

### Módulos 1 a 3 (teoria)
Front matter Jekyll → ⏱️ tempo + 📋 roteiro → 🎯 **Objetivos** → 💡 **Conceito** (com desenhos) → 🎬 **Vídeo** → ✏️ **Exemplo resolvido** → 🧰 **Pratique** → 📝 **Exercícios** (🟢🟡🔴) → 📌 **Resumo** → 📚 **Para saber mais** → navegação ← →

Desenhos da aula ficam em `assets/img/moduloN/` (SVG).

**Barra de negação:** escrever `<span class="ov">A</span>` ou `<span class="ov">A + B</span>` (aninhável). O estilo está em `assets/css/style.scss`. Não usar o caractere combinante (A̅) — não funciona sobre grupos.

### Módulo 4 (prática)
Mesma estrutura dos minicursos: Objetivos → Conceito → Circuito → `diagram.json` → Código → Experimento → Desafio → Resumo → navegação.

## Estrutura do repositório

```
README.md · index.md · _config.yml
GUIA-CONSTRUCAO.md · ESTADO-DO-PROJETO.md · COMO-PUBLICAR.md
modulo1-numeracao/ · modulo2-combinacional/ · modulo3-sequencial/ · modulo4-micropython/
ferramentas/   páginas HTML autocontidas (sem dependências externas)
exercicios/    listas, gabaritos, provas resolvidas
biblioteca.md  datasheets e documentação
assets/        banner, imagens, GIFs, wokwi-links.md
```

Nome dos arquivos de aula: `aulaM-N-tema.md` (ex.: `aula1-3-conversao-entre-bases.md`).

## Vídeos

- Sempre como **link que abre em nova aba**, nunca incorporado (o Google Sites bloqueia).
- Formato: `🎬 [Título do vídeo](https://youtu.be/ID)` + duração.
- Trechos específicos: `https://youtu.be/ID?t=SEGUNDOS`.
- **Vídeos em C/Arduino** (o curso usa MicroPython): aproveitar **só os trechos de teoria**, em qualquer módulo, e avisar claramente na aula: "⚠️ Este vídeo usa Arduino (linguagem C). Assista só até mm:ss — a parte de programação não faz parte deste curso."
- Quando só parte do vídeo interessa, manter o link inteiro e indicar o trecho em texto (ex.: "até 1:40 …").
- O README/index orienta o aluno a usar o resumo/perguntas do próprio YouTube.
- Enquanto o ID não for conhecido, usar o link da playlist e marcar `<!-- TODO: ID -->`.

## Ferramentas (🧰)

- Um único arquivo `.html` por ferramenta: HTML, CSS e JS juntos, sem bibliotecas externas.
- O aluno **não vê código**: digita, clica, vê o resultado e o passo a passo.
- Devem funcionar abertas direto do GitHub Pages.
- Toda ferramenta nova precisa ser **validada pelo professor** antes de entrar numa aula.

## GitHub Pages

- Tema Cayman. Links da tabela do `index.md` são **absolutos**: `https://rogeriomb-hub.github.io/sistemas-embarcados/...`
- No `README.md` os links são relativos (o GitHub resolve).

## Sincronização (repositório ↔ pasta do Mac)

- Existem duas cópias: o repositório no GitHub e a pasta `Embedded Systems/sistemas-embarcados` no iCloud do professor.
- **Antes de editar:** comparar as duas e trabalhar sobre a mais nova.
- **Em caso de dúvida ou divergência: o repositório é a referência.**
- **Depois de cada entrega:** atualizar o repositório e a pasta do Mac.
- Para detectar edições do professor no Mac, comparar com o **último commit sincronizado** (git archive), nunca com cópias do próprio Mac.

## Publicação

- Fluxo por PR: Claude cria branch, faz commits e abre PR; o professor revisa e faz o merge.
- Commits no formato `feat(modulo1): descrição` / `fix(aula1-3): descrição`.
- Sempre informar: arquivos novos / substituídos / removidos, título e descrição do commit.

## Regras pedagógicas

- Apresentar esboço e aguardar aprovação antes de produzir material grande.
- Ir devagar: um conceito por aula. GIFs nos pontos densos.
- Objetivos sempre explícitos.
- Não reaproveitar conteúdo copiando: apontar para minicursos e vídeos.
- Correções cirúrgicas: localizar o trecho exato antes de editar.
