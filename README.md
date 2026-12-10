# memoria-skills

Um conjunto de skills customizados do [Claude Code](https://claude.com/claude-code) que transforma um vault Markdown comum em um sistema de memória com portão humano: o agente **propõe**, você **revisa**, e um comando separado **aplica**.

[English below](#english).

---

## A ideia

A maioria dos sistemas de memória com IA escreve direto nas suas notas. Este não. Todo comando que lê ou interpreta alguma coisa produz um **arquivo de proposta** que você abre, edita ou joga fora. Nada chega ao vault antes de você rodar `/pessoal:gravar`.

```
diário do dia  ──▶  /pessoal:consolidar  ──▶  _pendente.md
fonte externa  ──▶  /pessoal:assimilar   ──▶  _pendente-assimilar.md
conversas      ──▶  /pessoal:sonhar      ──▶  _pendente-sonho.md
                                                │
                                      você lê e edita
                                                │
                        ┌───────────────────────┴───────────────────────┐
                  /pessoal:gravar                             /pessoal:descartar
              aplica, arquiva e commita                   apaga a proposta, e a
                                                          fonte continua no lugar
```

São cinco comandos, e um deles existe só para dizer não. É esse o ponto.

## Por que o portão importa

Um agente lendo o seu diário vai errar. Vai superinterpretar um comentário de passagem, perder o que de fato importou e inventar um resumo arrumado de um dia bagunçado. Isso é tolerável quando você vê o rascunho. Vira problema quando o rascunho entra calado num arquivo em que você vai confiar daqui a seis meses.

O arquivo de proposta é também onde mora a incerteza. Quando a fonte está vaga, os skills mandam deixar uma pergunta em vez de um chute.

## O que cada comando faz

| Comando | Lê | Produz |
|---|---|---|
| `/pessoal:consolidar` | O diário do dia, mais o `git log` de todo repositório com atividade no dia (o vault, os projetos e a pasta `dev`, se configurada) e as atas de reunião e notas de estudo do dia, se houver | `_pendente.md` com as edições sugeridas por arquivo, inclusive cartões do quadro de tarefas |
| `/pessoal:assimilar` | Uma fonte externa: PDF, imagem, arquivo do Office, HTML, CSV, EPUB, `.msg`, URL do YouTube | `_pendente-assimilar.md` com os pontos-chave extraídos |
| `/pessoal:sonhar [dias]` | Suas falas em todas as conversas do Claude Code na semana, mais as memórias e regras atuais | `_pendente-sonho.md`: memórias para corrigir, juntar, apagar, criar ou promover ao global |
| `/pessoal:gravar` | Qualquer um dos pendentes | Aplica, arquiva o diário e a fonte, commita e dá push só dos arquivos que tocou |
| `/pessoal:descartar` | Qualquer um dos pendentes | Apaga. O diário e a fonte permanecem, para você tentar de novo |
| `/pessoal:bomdia` | E-mails que chegaram, agenda de hoje e de amanhã (pelos conectores que você tiver) e o quadro de tarefas | Um resumo no terminal. Triagem de e-mail só pelas regras que você escrever; nada é enviado |

O `sonhar` vem da ideia de *dreaming*: uma revisão das memórias fora das sessões, porque dentro de uma sessão o Claude não vê que você corrigiu a mesma coisa em três projetos na semana. Rode uma vez por semana.

O `assimilar` usa leitura híbrida: formatos visuais (PDF, imagem) passam pela visão nativa do Claude, e formatos estruturados passam pelo [MarkItDown](https://github.com/microsoft/markitdown), que dispensa Office instalado.

## Formato do vault

Os skills assumem este layout. A pasta `vault-template/` deste repositório é um esqueleto pronto para copiar.

```
vault/
├── CLAUDE.md              contexto que o agente lê primeiro
├── perfil.md              quem você é, construído aos poucos
├── tarefas.md             quadro Kanban de tarefas (plugin Kanban do Obsidian)
├── YYYY.MM.DD.md          diário de hoje, na raiz
├── diario/registros/      diários arquivados após o gravar
├── areas/<nome>/CLAUDE.md áreas persistentes da vida
├── projetos/<nome>/       coisas com início e fim
├── pessoas/<nome>.md      um arquivo por pessoa
└── assimilar/             largue as fontes externas aqui
    └── processado/        arquivadas após o gravar
```

Áreas persistem, projetos terminam. Essa distinção é a única opinião que a estrutura impõe, e é ela que mantém navegável um vault de cinco anos.

O `tarefas.md` é um quadro do plugin [Kanban](https://github.com/mgmeyers/obsidian-kanban) do Obsidian: as colunas são prazos (Urgente, Esta semana, Próximas semanas, Aguardando, Algum dia, Concluídas) e cada cartão leva uma tag de grupo (`#casa`, `#trabalho`...). Sem o plugin, o arquivo continua sendo uma lista Markdown legível.

## Instalação

1. Instale o plugin pelo catálogo [rsilveirafh/claude-plugins](https://github.com/rsilveirafh/claude-plugins):

   ```bash
   claude plugin marketplace add rsilveirafh/claude-plugins
   claude plugin install pessoal@rsilveirafh-plugins
   ```

   Os comandos ficam como `/pessoal:consolidar`, `/pessoal:assimilar`, `/pessoal:sonhar`, `/pessoal:gravar`, `/pessoal:descartar` e `/pessoal:bomdia`. O Claude não os dispara sozinho: só rodam quando você digita. Para editar os prompts à vontade, copie cada `skills/<nome>/` (com a pasta `scripts/` do `sonhar`) para `~/.claude/skills/pessoal-<nome>/` em vez de instalar o plugin.

   Para atualizar depois: `claude plugin marketplace update rsilveirafh-plugins` e `claude plugin update pessoal@rsilveirafh-plugins`.

   **Vindo da versão 0.2 ou anterior?** O plugin se chamava `memoria`. Rode `claude plugin uninstall memoria@rsilveirafh-plugins` e instale o `pessoal`. O `~/.claude/memoria-config.json` continua sendo lido se não houver `pessoal-config.json`.

2. Copie `config.example.json` para `~/.claude/pessoal-config.json` e preencha:

```json
{
  "usuario": "nome.sobrenome",
  "vault": "/caminho/absoluto/para/o/vault",
  "github_user": "seu-usuario-github",
  "dev": "/caminho/absoluto/para/a/pasta/dos/repositorios"
}
```

   Campos opcionais:
   - `dev`: a pasta dos repositórios de código que o `consolidar` varre.
   - `sessoes`: pasta do vault onde um assistente de reunião ou de estudo grava um `.md` por sessão (`reuniao_YYYY-MM-DD-HHMM.md`, `estudo_YYYY-MM-DD-HHMM.md`). O `consolidar` lê as do dia.
   - `sonhar_ignorar`: trechos de nome de pasta de projeto que o `sonhar` pula (por exemplo, os de um empregador).
   - `backup_memorias`: comando que faz backup das memórias do Claude. O `gravar` lembra você de rodá-lo depois de aplicar um sonho.
   - `fuso` e `bomdia_regras`: fuso horário e a nota do vault com as regras de triagem de e-mail que o `bomdia` aplica.

3. Copie `vault-template/` para onde o seu vault vai morar e rode `git init`. O `gravar` commita e dá push a cada aplicação, então o vault precisa ser repositório. Privado.

   Abra a pasta como vault no [Obsidian](https://obsidian.md) e instale o plugin da comunidade **Kanban** (Configurações → Plugins da comunidade → Procurar → Kanban) para ver o `tarefas.md` como quadro.

4. Escreva o diário de hoje como `YYYY.MM.DD.md` na raiz do vault e rode `/pessoal:consolidar`.

Requisitos: Claude Code, git, Python 3 (o `sonhar` usa só a biblioteca padrão) e, para o `assimilar` cobrir formatos do Office e da web, `pipx install "markitdown[pdf,docx,pptx,xlsx,outlook]"`. No macOS, tudo sai pelo [Homebrew](https://brew.sh): `brew install git python pipx`. O Obsidian é opcional, mas é onde a revisão fica confortável.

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

Most AI memory setups write straight into your notes. This one does not. Every command that reads or interprets something produces a **proposal file** you can open, edit, or throw away. Nothing reaches your vault until you run `/pessoal:gravar`.

```
diary entry   ──▶  /pessoal:consolidar  ──▶  _pendente.md
external file ──▶  /pessoal:assimilar   ──▶  _pendente-assimilar.md
conversations ──▶  /pessoal:sonhar      ──▶  _pendente-sonho.md
                                                │
                                    you read and edit it
                                                │
                        ┌───────────────────────┴───────────────────────┐
                  /pessoal:gravar                            /pessoal:descartar
              applies, archives, commits                 deletes the proposal,
                                                         source material intact
```

Five commands, and one of them exists only to say no. That is the point.

### Why the gate matters

An agent reading your journal will get things wrong. It will over-interpret a passing remark, miss the thing that actually mattered, and invent a tidy summary of a messy day. That is tolerable when you see the draft. It is corrosive when the draft is silently appended to a file you trust six months later.

The proposal file is also where uncertainty goes. When the source is vague, the skills are told to leave a question rather than a guess.

### What each command does

| Command | Reads | Produces |
|---|---|---|
| `/pessoal:consolidar` | The day's diary entry, plus `git log` from every repo with activity that day (the vault, its projects and the optional `dev` folder), plus the day's meeting minutes and study notes, if any | `_pendente.md` with per-file suggested edits, task-board cards included |
| `/pessoal:assimilar` | One external source: PDF, image, Office file, HTML, CSV, EPUB, `.msg`, YouTube URL | `_pendente-assimilar.md` with extracted key points |
| `/pessoal:sonhar [days]` | Your messages across every Claude Code conversation that week, plus the current memories and rules | `_pendente-sonho.md`: memories to fix, merge, delete, create or promote to global |
| `/pessoal:gravar` | Any pending file | Applies edits, archives the diary and the source, commits and pushes only the files it touched |
| `/pessoal:descartar` | Any pending file | Deletes it. Diary and source stay, so you can retry |
| `/pessoal:bomdia` | New email, today's and tomorrow's calendar (through whatever connectors you have) and the task board | A terminal summary. Email triage only follows rules you write; nothing is sent |

`assimilar` uses a hybrid reading strategy: visual formats go through Claude's native vision, structured formats go through [MarkItDown](https://github.com/microsoft/markitdown), which needs no Office install.

### Vault shape

`vault-template/` in this repo is a working skeleton. Areas persist, projects end. That distinction is the only opinion the structure enforces, and it is what keeps a five-year-old vault navigable.

```
vault/
├── CLAUDE.md              context the agent reads first
├── perfil.md              who you are, built up over time
├── tarefas.md             Kanban task board (Obsidian Kanban plugin)
├── YYYY.MM.DD.md          today's diary, at the root
├── diario/registros/      diaries archived after gravar
├── areas/<name>/CLAUDE.md persistent life areas
├── projetos/<name>/       things with a start and an end
├── pessoas/<name>.md      one file per person
└── assimilar/             drop external sources here
    └── processado/        archived after gravar
```

### Install

1. Install the plugin from the [rsilveirafh/claude-plugins](https://github.com/rsilveirafh/claude-plugins) catalog: `claude plugin marketplace add rsilveirafh/claude-plugins`, then `claude plugin install pessoal@rsilveirafh-plugins`. The commands only run when you type them; Claude never fires them on its own. To hack on the prompts, copy each `skills/<name>/` folder (with `sonhar`'s `scripts/`) to `~/.claude/skills/pessoal-<name>/` instead.
2. Copy `config.example.json` to `~/.claude/pessoal-config.json` and fill it in. Optional keys: `dev`, `sessoes` (meeting and study notes), `sonhar_ignorar`, `backup_memorias`, `fuso` and `bomdia_regras` (email triage rules). Coming from 0.2 or earlier, when the plugin was called `memoria`: uninstall `memoria@rsilveirafh-plugins` and install `pessoal`; an existing `~/.claude/memoria-config.json` is still read.
3. Copy `vault-template/` to wherever your vault lives and `git init` it. Make it private, since `gravar` commits and pushes on every apply. Open it in Obsidian and install the community **Kanban** plugin to see `tarefas.md` as a board.
4. Write today's diary as `YYYY.MM.DD.md` at the vault root and run `/pessoal:consolidar`.

Requirements: Claude Code, git, Python 3, and `pipx install "markitdown[pdf,docx,pptx,xlsx,outlook]"` for Office and web formats. On macOS: `brew install git python pipx`.

### License

MIT.
