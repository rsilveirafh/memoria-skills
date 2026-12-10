---
name: descartar
description: Apaga `_pendente.md`, `_pendente-assimilar.md` e/ou `_pendente-sonho.md` sem aplicar. O diário, a fonte e as memórias continuam como estavam para tentar de novo.
disable-model-invocation: true
---

Leia o arquivo de configuração em `~/.claude/pessoal-config.json` (no Windows: `%USERPROFILE%\.claude\pessoal-config.json`). Se ele não existir, use `~/.claude/memoria-config.json`, o nome da época em que o plugin se chamava `memoria`.

O arquivo contém:
- `vault`: caminho local do vault

## O que fazer

Apague qualquer um destes arquivos que existir no vault:
- `[vault]/_pendente.md`
- `[vault]/_pendente-assimilar.md`
- `[vault]/_pendente-sonho.md` (as memórias em `~/.claude` ficam como estavam; o próximo `/pessoal:sonhar` relê as conversas)

**Não toque** no diário do dia (`[vault]/YYYY.MM.DD.md`) nem nas fontes brutas em `[vault]/assimilar/` — eles permanecem para você tentar outra vez depois.

**Não faça commit**: descartar pendentes é uma ação local que não vai pro git.

## Etapa final — Relatar

Informe:
- Quais pendentes foram apagados (ou se não havia nenhum)
- Lembrete: o diário e as fontes brutas continuam disponíveis
