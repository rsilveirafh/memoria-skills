---
name: assimilar
description: Ingere uma fonte externa colocada em `assimilar/` no vault (PDF, imagem, Office, HTML, CSV, EPUB, .msg, URL do YouTube) e grava `_pendente-assimilar.md` com os pontos-chave e as edições sugeridas. Só propõe; nada é aplicado antes do /pessoal:gravar.
argument-hint: [arquivo|url]
disable-model-invocation: true
allowed-tools: Read, Write, Glob, Grep, Bash(markitdown *), Bash(python *), Bash(python3 *), Bash(py *), PowerShell(markitdown *), PowerShell(python *), PowerShell(py *)
---

Leia o arquivo de configuração em `~/.claude/pessoal-config.json` (no Windows: `%USERPROFILE%\.claude\pessoal-config.json`). Se ele não existir, use `~/.claude/memoria-config.json`, o nome da época em que o plugin se chamava `memoria`.

O arquivo contém:
- `usuario`: nome.sobrenome
- `vault`: caminho local do vault
- `github_user`: usuário do GitHub

A pasta `[vault]/assimilar/` recebe fontes externas (PDFs, MDs, screenshots, transcrições, etc.). Subpasta `processado/YYYY-MM-DD/` recebe os arquivos arquivados após `/pessoal:gravar`. Subpasta `.temp/` é usada para conversões temporárias.

## Etapa 0 — Verificar conflito

Verifique se já existe `[vault]/_pendente-assimilar.md`. Se existir:
- Avise o usuário que há uma assimilação pendente
- Liste resumidamente o que foi assimilado
- Sugira `/pessoal:gravar` ou `/pessoal:descartar`
- Pare a execução.

## Etapa 1 — Determinar o arquivo a processar

Três formas de invocar:
1. **Sem argumento**: liste arquivos brutos na raiz de `[vault]/assimilar/` (ignore `processado/` e `.temp/`). Peça pra escolher.
2. **Com nome do arquivo**: localize na raiz. Se não achar, liste alternativas.
3. **Com nome + hint de área/projeto**: ex. `/pessoal:assimilar artigo.pdf saude`. Use o hint pra focar a análise.

## Etapa 2 — Validar formato e preparar leitura

Estratégia **híbrida**: formatos visuais ficam na **leitura nativa** do Claude (melhor fidelidade); formatos estruturados e do Office passam pelo **MarkItDown** (Microsoft), que converte tudo para Markdown limpo em Python puro — **sem depender do Office instalado**.

### Tier 1 — Leitura nativa (visão do Claude)

- `.pdf` — Read tool (se > 20 páginas, peça as páginas-chave). PDF de texto corrido muito longo, sem valor visual → use o Tier 2 pra evitar chunking.
- `.png`, `.jpg`, `.jpeg` — Read tool (visão). **Nunca** pela conversão (a visão do Claude é muito superior ao OCR cru).
- `.md`, `.txt` — leitura direta.

### Tier 2 — MarkItDown (conversão para Markdown)

Converta com MarkItDown gravando um `.md` em `[vault]/assimilar/.temp/` e **leia o `.md` com o Read tool**. Cobre:

- **Office**: `.docx`, `.doc`, `.xlsx`, `.xls`, `.pptx`, `.ppt`
- **Web/dados**: `.html`, `.htm`, `.csv`, `.json`, `.xml`
- **Outros**: `.epub`, `.zip`, `.msg` (Outlook); URLs do YouTube (transcrição)

**Linux e macOS:**

```bash
TEMP="[vault]/assimilar/.temp"
mkdir -p "$TEMP"
markitdown "[caminho do arquivo]" -o "$TEMP/[nome].md"
```

**Windows (PowerShell):**

```powershell
$source  = "[caminho completo do arquivo]"
$tempDir = "[vault]/assimilar/.temp"
if (-not (Test-Path $tempDir)) { New-Item -ItemType Directory -Path $tempDir | Out-Null }
$target  = Join-Path $tempDir ([System.IO.Path]::GetFileNameWithoutExtension($source) + ".md")
markitdown "$source" -o "$target"
```

> **Encoding**: sempre use `-o <arquivo>.md`. **Nunca capture o stdout** do `markitdown`, porque em vários terminais os acentos viram `�`. Gravado em arquivo, sai UTF-8 correto. Limpe `.temp/` ao final da Etapa 5.

### Fallback

1. **Instalar** (Python 3.10+): `pipx install "markitdown[pdf,docx,pptx,xlsx,outlook]"` (no macOS: `brew install pipx` antes; sem pipx, `pip install` com o mesmo argumento)
2. **Pandoc**, para formatos que o MarkItDown não cobrir: `pandoc entrada.ext -o saida.md`
3. **Manual**: exportar a fonte como PDF ou CSV pelo próprio aplicativo e reprocessar.

## Etapa 3 — Ler e analisar a fonte

Identifique:
- **Tipo**: artigo, documento médico, contrato, recibo, transcrição, screenshot, etc.
- **Pontos-chave**: definições, fatos, decisões, dados relevantes
- **Pessoas mencionadas**: cruze com `[vault]/pessoas/`
- **Áreas relevantes**: cruze com `[vault]/areas/`
- **Projetos relevantes**: cruze com `[vault]/projetos/`
- **Ambiguidade**: se não estiver claro em qual área cai, pergunte antes de continuar.

## Etapa 4 — Cruzar com o vault

Leia rapidamente os `CLAUDE.md` das áreas/projetos relevantes pra evitar duplicação e usar termos já adotados.

## Etapa 5 — Gerar `_pendente-assimilar.md`

Salve `[vault]/_pendente-assimilar.md`:

```
---
data: YYYY-MM-DD
status: pendente
tipo: assimilar
fonte: [nome do arquivo]
---
# Assimilação pendente — YYYY-MM-DD

## Origem
- Arquivo: `assimilar/[nome]`
- Tipo: [PDF/MD/imagem/etc]
- Resumo: [2-3 linhas]

## Pontos-chave extraídos
[lista curada, profundidade adequada — não copiar bruto]

## Sugestões de adição

### Para areas/[nome]/CLAUDE.md
- Seção sugerida: [nome]
- Trecho:
  ```
  [conteúdo em português com wikilinks naturais]
  ```

### Para projetos/[nome]/CLAUDE.md
[quando aplicável]

### Para perfil.md
[quando aplicável — info estrutural da pessoa]

## Pessoas mencionadas
- [[nome.sobrenome]] (já cadastrada)
- [novos → sugerir criar em pessoas/]

## Após aplicar
- Mover `assimilar/[nome]` para `assimilar/processado/YYYY-MM-DD/`

---
Revise no Obsidian.
Aprovar: /pessoal:gravar
Descartar: /pessoal:descartar
```

## Etapa 6 — Avisar o usuário

Mostre resumo: arquivo, áreas/projetos impactados, pessoas identificadas, pendência pronta pra revisão.
