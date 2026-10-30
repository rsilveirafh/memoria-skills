# memoria-skills

Um conjunto de skills customizados do [Claude Code](https://claude.com/claude-code) que transforma um vault Markdown comum em um sistema de memória com portão humano: o agente **propõe**, você **revisa**, e um comando separado **aplica**.

[English below](#english).

---

## A ideia

A maioria dos sistemas de memória com IA escreve direto nas suas notas. Este não. Todo comando que lê ou interpreta alguma coisa produz um **arquivo de proposta** que você abre, edita ou joga fora. Nada chega ao vault antes de você rodar `/memoria:gravar`.

```
diário do dia  ──▶  /memoria:consolidar  ──▶  _pendente.md
fonte externa  ──▶  /memoria:assimilar   ──▶  _pendente-assimilar.md
                                                │
                                      você lê e edita
                                                │
                        ┌───────────────────────┴───────────────────────┐
                  /memoria:gravar                             /memoria:descartar
              aplica, arquiva e commita                   apaga a proposta, e a
                                                          fonte continua no lugar
```

São quatro comandos, e um deles existe só para dizer não. É esse o ponto.

## Por que o portão importa

Um agente lendo o seu diário vai errar. Vai superinterpretar um comentário de passagem, perder o que de fato importou e inventar um resumo arrumado de um dia bagunçado. Isso é tolerável quando você vê o rascunho. Vira problema quando o rascunho entra calado num arquivo em que você vai confiar daqui a seis meses.

O arquivo de proposta é também onde mora a incerteza. Quando a fonte está vaga, os skills mandam deixar uma pergunta em vez de um chute.

## O que cada comando faz

| Comando | Lê | Produz |
|---|---|---|
| `/memoria:consolidar` | O diário do dia, mais o `git log` de cada projeto mencionado que tenha repositório | `_pendente.md` com as edições sugeridas por arquivo |
| `/memoria:assimilar` | Uma fonte externa: PDF, imagem, arquivo do Office, HTML, CSV, EPUB, `.msg`, URL do YouTube | `_pendente-assimilar.md` com os pontos-chave extraídos |
| `/memoria:gravar` | Qualquer um dos pendentes | Aplica, arquiva o diário e a fonte, commita e dá push |
| `/memoria:descartar` | Qualquer um dos pendentes | Apaga. O diário e a fonte permanecem, para você tentar de novo |

O `assimilar` usa leitura híbrida: formatos visuais (PDF, imagem) passam pela visão nativa do Claude, e formatos estruturados passam pelo [MarkItDown](https://github.com/microsoft/markitdown), que dispensa Office instalado.

## Formato do vault

Os skills assumem este layout. A pasta `vault-template/` deste repositório é um esqueleto pronto para copiar.

```
vault/
├── CLAUDE.md              contexto que o agente lê primeiro
├── perfil.md              quem você é, construído aos poucos
├── tarefas.md             tarefas em aberto
├── YYYY.MM.DD.md          diário de hoje, na raiz
├── diario/registros/      diários arquivados após o gravar
├── areas/<nome>/CLAUDE.md áreas persistentes da vida
├── projetos/<nome>/       coisas com início e fim
├── pessoas/<nome>.md      um arquivo por pessoa
└── assimilar/             largue as fontes externas aqui
    └── processado/        arquivadas após o gravar
```

Áreas persistem, projetos terminam. Essa distinção é a única opinião que a estrutura impõe, e é ela que mantém navegável um vault de cinco anos.

## Instalação

1. Instale o plugin pelo catálogo [rsilveirafh/claude-plugins](https://github.com/rsilveirafh/claude-plugins):

   ```bash
   claude plugin marketplace add rsilveirafh/claude-plugins
   claude plugin install memoria@rsilveirafh-plugins
   ```

   Os comandos ficam como `/memoria:consolidar`, `/memoria:assimilar`, `/memoria:gravar` e `/memoria:descartar`. O Claude não os dispara sozinho: só rodam quando você digita. Para editar os prompts à vontade, copie cada `skills/<nome>/SKILL.md` para `~/.claude/commands/memoria/<nome>.md` em vez de instalar o plugin.

2. Copie `config.example.json` para `~/.claude/memoria-config.json` e preencha:

```json
{
  "usuario": "nome.sobrenome",
  "vault": "/caminho/absoluto/para/o/vault",
  "github_user": "seu-usuario-github"
}
```

3. Copie `vault-template/` para onde o seu vault vai morar e rode `git init`. O `gravar` commita e dá push a cada aplicação, então o vault precisa ser repositório. Privado.

4. Escreva o diário de hoje como `YYYY.MM.DD.md` na raiz do vault e rode `/memoria:consolidar`.

Requisitos: Claude Code, git, e Python com `pip install "markitdown[pdf,docx,pptx,xlsx,outlook]"` se quiser que o `assimilar` cubra formatos do Office e da web.

## Observações

Os prompts estão em português, do namespace ao corpo dos skills. A língua do prompt molda o que o modelo escreve, então traduzir exige cuidado e não é localizar e substituir. O padrão é a parte reaproveitável.

Rodam diariamente sobre um vault real desde maio de 2026. São opinados de propósito. Bifurque e troque as opiniões.

## Licença

MIT.

---

## English

A set of [Claude Code](https://claude.com/claude-code) custom skills that turn a plain Markdown vault into a memory system with a human gate: the agent **proposes**, you **review**, a separate command **applies**.

**The commands and prompts are in Portuguese**, namespace included. The pattern below is the part worth stealing.

### The idea

Most AI memory setups write straight into your notes. This one does not. Every command that reads or interprets something produces a **proposal file** you can open, edit, or throw away. Nothing reaches your vault until you run `/memoria:gravar`.

```
diary entry   ──▶  /memoria:consolidar  ──▶  _pendente.md
external file ──▶  /memoria:assimilar   ──▶  _pendente-assimilar.md
                                                │
                                    you read and edit it
                                                │
                        ┌───────────────────────┴───────────────────────┐
                  /memoria:gravar                            /memoria:descartar
              applies, archives, commits                 deletes the proposal,
                                                         source material intact
```

Four commands, and one of them exists only to say no. That is the point.

### Why the gate matters

An agent reading your journal will get things wrong. It will over-interpret a passing remark, miss the thing that actually mattered, and invent a tidy summary of a messy day. That is tolerable when you see the draft. It is corrosive when the draft is silently appended to a file you trust six months later.

The proposal file is also where uncertainty goes. When the source is vague, the skills are told to leave a question rather than a guess.

### What each command does

| Command | Reads | Produces |
|---|---|---|
| `/memoria:consolidar` | The day's diary entry, plus `git log` from any project mentioned that has a repo | `_pendente.md` with per-file suggested edits |
| `/memoria:assimilar` | One external source: PDF, image, Office file, HTML, CSV, EPUB, `.msg`, YouTube URL | `_pendente-assimilar.md` with extracted key points |
| `/memoria:gravar` | Either pending file | Applies edits, archives the diary and the source, commits and pushes |
| `/memoria:descartar` | Either pending file | Deletes it. Diary and source stay, so you can retry |

`assimilar` uses a hybrid reading strategy: visual formats go through Claude's native vision, structured formats go through [MarkItDown](https://github.com/microsoft/markitdown), which needs no Office install.

### Vault shape

`vault-template/` in this repo is a working skeleton. Areas persist, projects end. That distinction is the only opinion the structure enforces, and it is what keeps a five-year-old vault navigable.

```
vault/
├── CLAUDE.md              context the agent reads first
├── perfil.md              who you are, built up over time
├── tarefas.md             open tasks
├── YYYY.MM.DD.md          today's diary, at the root
├── diario/registros/      diaries archived after gravar
├── areas/<name>/CLAUDE.md persistent life areas
├── projetos/<name>/       things with a start and an end
├── pessoas/<name>.md      one file per person
└── assimilar/             drop external sources here
    └── processado/        archived after gravar
```

### Install

1. Install the plugin from the [rsilveirafh/claude-plugins](https://github.com/rsilveirafh/claude-plugins) catalog: `claude plugin marketplace add rsilveirafh/claude-plugins`, then `claude plugin install memoria@rsilveirafh-plugins`. The commands only run when you type them; Claude never fires them on its own. To hack on the prompts, copy each `skills/<name>/SKILL.md` to `~/.claude/commands/memoria/<name>.md` instead.
2. Copy `config.example.json` to `~/.claude/memoria-config.json` and fill it in.
3. Copy `vault-template/` to wherever your vault lives and `git init` it. Make it private, since `gravar` commits and pushes on every apply.
4. Write today's diary as `YYYY.MM.DD.md` at the vault root and run `/memoria:consolidar`.

Requirements: Claude Code, git, and Python with `pip install "markitdown[pdf,docx,pptx,xlsx,outlook]"` for Office and web formats.

### License

MIT.
