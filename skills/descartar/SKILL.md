---
name: descartar
description: Apaga `_pendente.md` e/ou `_pendente-assimilar.md` sem aplicar. O diário e a fonte continuam no lugar para tentar de novo.
disable-model-invocation: true
---

Leia o arquivo de configuração em `~/.claude/memoria-config.json`.

O arquivo contém:
- `vault`: caminho local do vault

## O que fazer

Apague qualquer um destes arquivos que existir no vault:
- `[vault]/_pendente.md`
- `[vault]/_pendente-assimilar.md`

**Não toque** no diário do dia (`[vault]/diario/YYYY.MM.DD.md`) nem nas fontes brutas em `[vault]/assimilar/` — eles permanecem para você tentar outra vez depois.

**Não faça commit**: descartar pendentes é uma ação local que não vai pro git.

## Etapa final — Relatar

Informe:
- Quais pendentes foram apagados (ou se não havia nenhum)
- Lembrete: o diário e as fontes brutas continuam disponíveis
