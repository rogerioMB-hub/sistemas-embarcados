# Guia de construção — Sistemas Embarcados

Convenções do repositório da disciplina. Leia antes de produzir material novo.

## Princípio central: contato gradual com a programação

- **Módulos 1 a 3:** o aluno **não vê código**. Todo apoio é fechado: vídeos, páginas interativas, planilhas e Wokwi sem microcontrolador.
- **Fim do Módulo 3 (aula 3.5):** primeiro contato com o ESP32 como **caixa-preta**. O projeto vem pronto, o aluno dá play e interage. A aula não comenta o código.
- **Módulo 4 (aula 4.5):** "abrindo a caixa". O primeiro código lido é o do contador da aula 3.5, que o aluno já conhece pelo comportamento.
- Depois: modificar um número, depois uma linha, depois escrever.

## Estrutura das aulas

### Módulos 1 a 3 (teoria)
Front matter Jekyll → **Objetivos** → **Conceito** → 🎬 **Vídeo** → **Exemplo resolvido** → 🧰 **Pratique** → 📝 **Exercícios** → **Resumo** → navegação ← →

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
- Vídeos com código (ex.: 74HC595 com Arduino) antes do Módulo 4: indicar **só o trecho de teoria**.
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
