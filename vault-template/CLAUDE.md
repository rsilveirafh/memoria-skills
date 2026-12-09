# Vault de memória

Vault pessoal em Markdown, lido e escrito pelos skills do `memoria-skills`.

## Estrutura

```
vault/
├── CLAUDE.md                 este arquivo
├── perfil.md                 auto-perfil
├── tarefas.md                quadro Kanban de tarefas
├── YYYY.MM.DD.md             diário do dia, na raiz
├── _config/templates/        modelos de diário e de projeto
├── diario/registros/         diários arquivados após o gravar
├── areas/[nome]/CLAUDE.md    áreas persistentes
├── projetos/[nome]/CLAUDE.md projetos com início e fim
├── pessoas/[nome].md         uma pessoa por arquivo
└── assimilar/                fontes externas
    └── processado/YYYY-MM-DD/
```

## Fluxo

| Comando | Quando usar |
|---|---|
| `/memoria:consolidar` | Fim do dia, transforma o diário em sugestões |
| `/memoria:assimilar [arquivo]` | Ingerir uma fonte externa |
| `/memoria:gravar` | Aplica os pendentes, arquiva e commita |
| `/memoria:sonhar [dias]` | Uma vez por semana, revisa as memórias do Claude a partir das conversas |
| `/memoria:descartar` | Descarta os pendentes sem aplicar |

Todos seguem **propor, revisar, aplicar**. Nada é gravado sem revisão.

## Convenções

- **Datas**: `YYYY-MM-DD` na prosa, `YYYY.MM.DD.md` no nome do diário.
- **Wikilinks**: `[[nome.sobrenome]]`, `[[areas/saude/CLAUDE]]`.
- **Áreas** persistem. **Projetos** têm início e fim.
- Uma pessoa por arquivo, sem segmentação por grupo.
- **tarefas.md é um quadro do plugin Kanban** do Obsidian: cada `## ` é uma coluna e cada `- [ ]` é um cartão, com uma tag de grupo no fim (`#casa`, `#trabalho`...). Tarefa nova entra logo abaixo do título da coluna; nada de texto solto nem título novo sem querer criar coluna. O bloco `%% kanban:settings %%` fica sempre por último.

## Privacidade

Este vault deve ser um repositório **privado**. O `gravar` commita e dá push a cada aplicação.
