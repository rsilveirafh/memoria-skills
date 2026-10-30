---
name: gravar
description: Aplica `_pendente.md` e/ou `_pendente-assimilar.md` revisados nos arquivos do vault, arquiva o diário e a fonte, commita e dá push.
disable-model-invocation: true
---

Leia o arquivo de configuração em `~/.claude/memoria-config.json`.

O arquivo contém:
- `usuario`: nome.sobrenome
- `vault`: caminho local do vault (clone git)
- `github_user`: usuário do GitHub

## Etapa 0 — Detectar pendentes

Verifique no vault:
- `[vault]/_pendente.md` — saída do `/memoria:consolidar`
- `[vault]/_pendente-assimilar.md` — saída do `/memoria:assimilar`

Se nenhum existir, avise e pare.
Se um existir, processe.
Se ambos existirem, processe `_pendente.md` primeiro, depois `_pendente-assimilar.md`.

Verifique `status: pendente` no frontmatter antes de processar.

---

## Caso A — `_pendente.md`

### 1. Para perfil.md
- Adicione conteúdo nas seções corretas, mantenha frontmatter e wikilinks.

### 2. Para tarefas.md
- Adicione novas tarefas; marque [x] as concluídas; mova-as para a seção "Concluídas".

### 3. Para areas/[nome]/CLAUDE.md e projetos/[nome]/CLAUDE.md
- Aplique cada sugestão na seção certa, preservando frontmatter e estrutura.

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

## Etapa final — Commit + push automáticos

Execute na sequência (no diretório `[vault]`):

```powershell
cd "[vault]"
git add .
git commit -m "memoria: [data] — [resumo curto: X projetos, Y áreas, Z tarefas]"
git push
```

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
