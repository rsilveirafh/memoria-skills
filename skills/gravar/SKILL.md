---
name: gravar
description: Aplica `_pendente.md`, `_pendente-assimilar.md` e/ou `_pendente-sonho.md` revisados, arquiva o diário e a fonte, e commita e dá push só dos arquivos que tocou.
disable-model-invocation: true
---

Leia o arquivo de configuração em `~/.claude/pessoal-config.json` (no Windows: `%USERPROFILE%\.claude\pessoal-config.json`). Se ele não existir, use `~/.claude/memoria-config.json`, o nome da época em que o plugin se chamava `memoria`.

O arquivo contém:
- `usuario`: nome.sobrenome
- `vault`: caminho local do vault (clone git)
- `github_user`: usuário do GitHub
- `backup_memorias` (opcional): comando que copia as memórias do Claude para um backup (ex.: um script que versiona `~/.claude`). Se existir, lembre o usuário de rodá-lo depois do caso C.

## Etapa 0 — Detectar pendentes

Verifique no vault:
- `[vault]/_pendente.md` — saída do `/pessoal:consolidar`
- `[vault]/_pendente-assimilar.md` — saída do `/pessoal:assimilar`
- `[vault]/_pendente-sonho.md` — saída do `/pessoal:sonhar`

Se nenhum existir, avise e pare.
Processe os que existirem nesta ordem: `_pendente.md`, `_pendente-assimilar.md`, `_pendente-sonho.md`.

Verifique `status: pendente` no frontmatter antes de processar. O usuário pode ter editado ou apagado itens do pendente: aplique **só o que estiver escrito**.

Durante a aplicação, **anote cada arquivo do vault que você criar, alterar, mover (origem e destino) ou apagar**. Essa lista é o que vai para o commit.

---

## Caso A — `_pendente.md`

### 1. Para perfil.md
- Adicione conteúdo nas seções corretas, mantenha frontmatter e wikilinks.

### 2. Para tarefas.md (quadro Kanban)
- **Adicionar**: o cartão entra logo abaixo do título da coluna indicada, com a tag de grupo no fim.
- **Mover**: tire o cartão da coluna atual e ponha logo abaixo do título da coluna nova.
- **Concluir**: marque `[x]` e leve o cartão para o topo da coluna Concluídas, logo abaixo da linha `**Complete**`. Cartão `[x]` esquecido em outra coluna vai para lá também.
- Nada de texto solto, título `#` ou `## ` novo (cada `## ` vira uma coluna). O bloco `%% kanban:settings %%` fica sempre por último no arquivo.

### 3. Para areas/[nome]/CLAUDE.md e projetos/[caminho]/CLAUDE.md
- Aplique cada sugestão na seção certa, preservando frontmatter e estrutura.
- Mudança de fase aprovada: `git mv` da pasta para a fase nova, `status:` atualizado e todo link para o caminho antigo corrigido no vault e nas memórias do Claude (`~/.claude/projects/*/memory/`). Origem e destino entram no commit.

### 4. Arquivamento do diário
- Mova o diário do dia da **raiz do vault** (`[vault]/YYYY.MM.DD.md`) para `[vault]/diario/registros/`.

### 5. Limpeza
- Apague `[vault]/_pendente.md`.

---

## Caso B — `_pendente-assimilar.md`

### 1. Para areas/projetos/perfil/pessoas
- Aplique cada sugestão; crie arquivos novos em `[vault]/pessoas/[nome.sobrenome].md` quando indicado.

### 2. Arquivamento da fonte
- Crie `[vault]/assimilar/processado/YYYY-MM-DD/` se necessário.
- Mova o arquivo bruto de `[vault]/assimilar/[nome]` pra lá.

### 3. Limpeza
- Apague `[vault]/_pendente-assimilar.md`.

---

## Caso C — `_pendente-sonho.md`

As mudanças daqui são quase todas **fora do vault**: memórias em `~/.claude/projects/*/memory/` e regras globais em `~/.claude/CLAUDE.md`.

### 1. Antes de mexer
- Para cada arquivo que vai mudar ou sumir, confira se ele ainda está como o sonho viu (alguma sessão pode ter mexido depois). Se mudou, não sobrescreva: avise e pule o item.

### 2. Aplicar, nesta ordem
1. **Corrigir**: troque o conteúdo pelo texto novo.
2. **Juntar**: escreva o texto final na memória que fica e apague a outra.
3. **Novas memórias**: crie o arquivo.
4. **Promover ao global**: acrescente a linha no `~/.claude/CLAUDE.md` e apague as memórias locais listadas.
5. **Apagar**: apague os arquivos listados.
6. **Índices**: em cada `MEMORY.md` afetado, tire as linhas dos arquivos apagados, acrescente as das memórias novas e aplique os ajustes da seção 6.

### 3. Conferir
- Nenhuma linha de `MEMORY.md` apontando para arquivo que não existe, nenhum arquivo novo fora do índice.

### 4. Limpeza
- Apague `[vault]/_pendente-sonho.md`.
- Se o vault não mudou, não há commit do vault para este caso.
- Se o config tiver `backup_memorias`, lembre o usuário de rodar esse comando, já que as memórias mudaram fora do vault.

---

## Etapa final — Commit + push automáticos

Outras sessões do Claude podem estar mexendo no vault ao mesmo tempo. Por isso **nunca use `git add .` nem `git add -A`**: o commit leva só os arquivos que esta aplicação tocou, a lista anotada na Etapa 0.

Execute na sequência (no diretório `[vault]`; os comandos são os mesmos no PowerShell):

```bash
cd "[vault]"
git add -- <cada arquivo criado, alterado ou apagado; nos movidos, origem e destino>
git status --short   # conferir: o que está staged é só o desta aplicação
git commit -m "memoria: [data] — [resumo curto: X projetos, Y áreas, Z tarefas]"
git push
```

Se `git status` mostrar outros arquivos modificados que não são desta aplicação, deixe-os fora do commit e mencione no relato ("ficaram fora: …").

**Mensagem de commit**: descreva em uma linha curta o que mudou. Exemplos:
- `memoria: 2026-05-20 — consolidar (3 áreas, 2 tarefas novas)`
- `memoria: 2026-05-20 — assimilar exame-sangue.pdf (área saúde)`
- `memoria: 2026-05-20 — consolidar + assimilar`

**Se o push falhar** (sem remote configurado, sem chave SSH, sem internet, etc.):
- Não trate como erro fatal
- Avise o usuário com o output do git
- Sugira: "rodar `git push` manualmente no `[vault]` depois"

**Se o commit não tiver mudanças** (`nothing to commit`):
- Avise mas não falhe — pode acontecer se o pendente não modificou nada efetivamente

---

## Etapa final — Relatar

Informe:
- Quais pendentes foram processados
- Quais arquivos foram modificados (lista breve)
- Onde o diário foi arquivado
- Para onde a fonte bruta foi movida
- Resultado do commit (hash + mensagem)
- Resultado do push (sucesso ou erro)
- Se algum arquivo de pessoa foi criado
- No caso C: memórias corrigidas, criadas, juntadas e apagadas, e o que subiu para o global
- Arquivos modificados no vault que ficaram fora do commit
