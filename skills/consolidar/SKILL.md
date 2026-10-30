---
name: consolidar
description: Lê o diário do dia (YYYY.MM.DD.md na raiz do vault) e o git log dos projetos mencionados e grava `_pendente.md` com as edições sugeridas por arquivo do vault. Só propõe; nada é aplicado antes do /memoria:gravar.
disable-model-invocation: true
allowed-tools: Read, Write, Glob, Grep, Bash(git *)
---

Leia o arquivo de configuração em `~/.claude/memoria-config.json`.

O arquivo contém:
- `usuario`: nome.sobrenome
- `vault`: caminho local do vault (clone git)
- `github_user`: usuário do GitHub

Com esses caminhos, localize:
1. O arquivo do dia no formato `YYYY.MM.DD.md` na **raiz do vault** (`[vault]/YYYY.MM.DD.md`). (Diários já arquivados ficam em `[vault]/diario/registros/`; se precisar consolidar um dia antigo ainda não arquivado, ele também estará na raiz.)
2. O arquivo `[vault]/tarefas.md`
3. As áreas existentes em `[vault]/areas/` e projetos em `[vault]/projetos/`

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

## Etapa 2 — Cross-reference com git dos projetos

Para cada **projeto** mencionado (em `[vault]/projetos/[nome]/`):
1. Se a pasta `[vault]/projetos/[nome]/.git` existir, execute:
   - `git -C "[vault]/projetos/[nome]" log --since="midnight" --oneline --name-status`
   - Se não houver commits hoje, tente: `git -C "[vault]/projetos/[nome]" diff --name-only HEAD~1`
2. Cruze os arquivos modificados com o que foi escrito no diário; adicione informações que complementem.
3. Se a pasta não tiver git, pule sem aviso (projetos nem sempre têm repositório).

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
- [ ] [novas tarefas identificadas nos próximos passos]

### Concluir (riscar)
- [x] [tarefas marcadas como concluídas hoje]

## Para areas/[nome]/CLAUDE.md
[trecho exato a adicionar em cada seção da área]

## Para projetos/[nome]/CLAUDE.md
[trecho exato a adicionar em cada seção do projeto]

### Atividade git detectada
[quando aplicável — commits/arquivos modificados que complementam o diário]

---
Revise as sugestões acima.
Se aprovar, digite: /memoria:gravar
Se quiser descartar, digite: /memoria:descartar
```

## Etapa 4 — Avisar o usuário

Mostre um resumo: áreas e projetos mencionados, novas tarefas, tarefas concluídas. Indique claramente a origem de cada informação (diário, git). Não invente conteúdo — se algo está vago no diário, deixe como pergunta no `_pendente.md` para o humano decidir.

## Princípios

- **Conciso**: sugestões enxutas, não verbosas
- **Datado**: tudo que entra em histórico tem `YYYY-MM-DD`
- **Wikilinks**: use `[[areas/saude/CLAUDE|saúde]]`, `[[nome.sobrenome]]`, `[[perfil]]` quando fizer sentido
- **Nunca duplica**: se uma tarefa já existe em `tarefas.md`, não sugira adicionar de novo — só atualizar/completar
