---
name: consolidar
description: Lê o diário do dia (YYYY.MM.DD.md na raiz do vault) e o git dos repositórios com atividade no dia e grava `_pendente.md` com as edições sugeridas por arquivo do vault. Só propõe; nada é aplicado antes do /pessoal:gravar.
disable-model-invocation: true
allowed-tools: Read, Write, Glob, Grep, Bash(git *), Bash(find *), Bash(ls *)
---

Leia o arquivo de configuração em `~/.claude/pessoal-config.json` (no Windows: `%USERPROFILE%\.claude\pessoal-config.json`). Se ele não existir, use `~/.claude/memoria-config.json`, o nome da época em que o plugin se chamava `memoria`.

O arquivo contém:
- `usuario`: nome.sobrenome
- `vault`: caminho local do vault (clone git)
- `github_user`: usuário do GitHub
- `dev` (opcional): pasta onde ficam os repositórios de código. Se faltar, a varredura da Etapa 2 olha só o vault e os projetos com `.git` dentro dele.
- `sessoes` (opcional): pasta, relativa ao vault, onde um assistente de reunião ou de estudo grava um `.md` por sessão (`reuniao_YYYY-MM-DD-HHMM.md`, `estudo_YYYY-MM-DD-HHMM.md`). Se faltar, pule a Etapa 1b.

Com esses caminhos, localize:
1. O arquivo do dia no formato `YYYY.MM.DD.md` na **raiz do vault** (`[vault]/YYYY.MM.DD.md`). Diários já arquivados ficam em `[vault]/diario/registros/`; um dia antigo ainda não consolidado também estará na raiz.
2. O quadro `[vault]/tarefas.md` (formato na seção "Tarefas" abaixo).
3. As áreas em `[vault]/areas/` e os projetos em `[vault]/projetos/`. Projetos podem estar agrupados em subpastas (por tipo ou por fase): procure o `CLAUDE.md` em qualquer profundidade (`find [vault]/projetos -name CLAUDE.md`).
4. Se houver `sessoes`: as sessões do dia em `[vault]/[sessoes]/`. Sem diário mas com sessão no dia, consolide só as sessões.

## Etapa 1 — Analisar o diário

Leia o arquivo do dia e identifique:
- Quais **áreas** foram mencionadas (saúde, finanças, aprendizado, carreira, pesquisa, código, viagens, escritos, ou outras)
- Quais **projetos** foram mencionados
- Quais **pessoas** foram mencionadas (família, amigos, profissionais)
- Quais **decisões** foram tomadas
- Quais **problemas resolvidos** / aprendizados aconteceram
- Quais **próximos passos** foram definidos
- Quais **tarefas concluídas** hoje
- O que é **informação para o perfil** (`perfil.md`)

## Etapa 1b — Sessões gravadas do dia (só com `sessoes`)

Para cada `reuniao_YYYY-MM-DD-*.md` do dia:
- Leia **a ata** (do topo até a transcrição): resumo, decisões, tarefas, pendências, próximos passos. É a fonte principal.
- Use a transcrição só para conferir um ponto vago da ata (quem assumiu a tarefa, qual prazo). Não resuma a transcrição inteira.
- Ignore as respostas que o assistente deu durante a reunião: são sugestões, não fatos. O que virou fala do usuário já está na transcrição.
- Ligue cada reunião às áreas, projetos e pessoas a que ela se refere e extraia o mesmo da Etapa 1.
- Tarefa de outra pessoa não vira cartão: entra no projeto como acompanhamento ("aguardando X: ...").
- Sem ata (sessão encerrada antes de ela ser escrita): avise no resumo e não tire conclusões só da transcrição.

Para cada `estudo_YYYY-MM-DD-*.md` do dia (aula, vídeo, palestra):
- Leia as notas do topo; a transcrição só serve para conferir.
- Ligue o estudo à área de aprendizado e ao projeto de estudo a que ele pertence. Sugira uma linha datada no histórico com o link `[[[sessoes]/estudo_YYYY-MM-DD-HHMM|título]]`, não a cópia das notas.
- Dúvidas viram cartão só quando forem concretas (ler um artigo citado, refazer um exercício).
- O que vier marcado como complemento do assistente não é conteúdo da aula: não trate como fato aprendido sem conferir.

## Etapa 2 — Varrer os repositórios do dia

Muita coisa do dia só aparece no git dos projetos de código, que costumam morar fora do vault. Por isso a varredura é **de todos os repositórios**, não só dos mencionados no diário:

1. Para o próprio vault, para cada pasta de `[dev]` que tenha `.git` e para cada projeto do vault com `.git` próprio, execute:
   - `git -C "<repo>" log --all --since="midnight" --format="%h %ad %s" --date=format:%H:%M`
   - `git -C "<repo>" status --porcelain | wc -l` (alterações sem commit)
   - Considere só os repositórios com commit hoje ou com alteração sem commit.
2. Para cada repositório com atividade:
   - Ligue-o ao projeto do vault (pelo nome do repo, por um campo "Onde mora" na nota ou por um `grep` do nome do repo no vault). Se existir a memória do Claude do projeto (`~/.claude/projects/<caminho-do-repo-com-hífens>/memory/MEMORY.md`), leia para entender o estado e os próximos passos.
   - Resuma os commits do dia em uma linha datada para o histórico do projeto (versões, funções novas, decisões). Não liste commit por commit.
   - Se o repositório **não tem nota no vault**, sugira criar uma e pergunte o que faltar para isso.
   - Alteração sem commit há mais de um dia: avise no resumo.
3. Cruze tudo com o diário: o git complementa, o diário tem a palavra final sobre decisões.

## Etapa 3 — Gerar `_pendente.md`

Salve `[vault]/_pendente.md` com este formato:

```
---
data: YYYY-MM-DD
status: pendente
---
# Sugestões de atualização — YYYY-MM-DD

## Para perfil.md
[sugestões para o auto-perfil — só quando aparecer algo que vale registrar permanentemente]

## Para tarefas.md
### Adicionar
- [ ] [cartão novo] #grupo → coluna [nome da coluna]

### Mover
- [cartão existente] → coluna [nome da coluna] (prazo mudou, ficou urgente, passou a esperar alguém)

### Concluir
- [x] [cartões concluídos hoje] → Concluídas

## Para areas/[nome]/CLAUDE.md
[trecho exato a adicionar em cada seção da área]

## Para projetos/[caminho]/CLAUDE.md
[trecho exato a adicionar em cada seção do projeto]

### Atividade git detectada
[por projeto: o resumo dos commits do dia]

## Repositórios do dia
[um por linha: repo, commits de hoje, alterações sem commit]

## Sessões do dia
[só com `sessoes`: uma linha por reunião ou estudo, com o link, com quem ou de quê, e para onde foram as sugestões acima]

---
Revise as sugestões acima.
Se aprovar, digite: /pessoal:gravar
Se quiser descartar, digite: /pessoal:descartar
```

Seções sem conteúdo podem sair do arquivo.

## Etapa 4 — Avisar o usuário

Mostre um resumo: áreas e projetos mencionados, tarefas novas, movidas e concluídas. Indique a origem de cada informação (diário, sessão gravada ou git). Não invente conteúdo — se algo está vago no diário, deixe como pergunta no `_pendente.md` para o humano decidir.

## Tarefas

O `tarefas.md` é um quadro do plugin **Kanban** do Obsidian:
- Cada título `## ` é uma coluna (no modelo: Urgente, Esta semana, Próximas semanas, Aguardando, Algum dia, Concluídas). Use as colunas que existirem no arquivo.
- Cada `- [ ]` é um cartão: uma tarefa, com uma tag de grupo no fim (`#casa`, `#trabalho`...). Prefira as tags que já aparecem no quadro; tag nova só se nenhuma servir, e avise.
- Tarefa de outra pessoa não vira cartão: entra no projeto como acompanhamento ("aguardando X: ..."), ou na coluna Aguardando se o usuário depende dela.

## Mudança de fase

Se o vault agrupa projetos em subpastas de fase (ex.: `1-em-andamento/`, `3-concluidos/`) e o diário ou o git mostrar que um projeto mudou de fase, sugira mover a pasta, trocar o `status:` e corrigir os links para o caminho antigo, no vault e nas memórias do Claude (`~/.claude/projects/*/memory/`).

## Princípios

- **Conciso**: sugestões enxutas, não verbosas
- **Datado**: tudo que entra em histórico tem `YYYY-MM-DD`
- **Wikilinks**: use `[[areas/saude/CLAUDE|saúde]]`, `[[nome.sobrenome]]`, `[[perfil]]` quando fizer sentido
- **Nunca duplica**: se a tarefa já existe no quadro, não sugira de novo — só mover ou concluir
