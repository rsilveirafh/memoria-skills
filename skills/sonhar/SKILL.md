---
name: sonhar
description: Uma vez por semana, lê as suas falas em todas as conversas do Claude Code junto com as memórias e regras atuais e grava `_pendente-sonho.md` propondo corrigir, juntar, apagar e criar memórias. Só propõe; nada é aplicado antes do /pessoal:gravar.
argument-hint: [dias]
disable-model-invocation: true
allowed-tools: Read, Write, Glob, Grep, Bash(python3 *), Bash(python *), Bash(py *), Bash(ls *), Bash(grep *), Bash(rm -rf *)
---

Leia o arquivo de configuração em `~/.claude/pessoal-config.json` (no Windows: `%USERPROFILE%\.claude\pessoal-config.json`). Se ele não existir, use `~/.claude/memoria-config.json`, o nome da época em que o plugin se chamava `memoria`.

O arquivo contém:
- `usuario`: nome.sobrenome
- `vault`: caminho local do vault
- `dev` (opcional): pasta dos repositórios de código
- `sonhar_ignorar` (opcional): lista de trechos de nome de pasta de projeto que o sonho deve pular (ex.: projetos de um empregador)

## Para que serve

Durante uma sessão, o Claude só enxerga aquela sessão: não percebe que você corrigiu a mesma coisa em três projetos diferentes na semana, nem que uma memória ficou velha. Este comando roda **fora das sessões**, uma vez por semana. Ele lê as conversas de todos os projetos junto com as memórias e **propõe** uma memória melhor. Nada é aplicado sem você aprovar pelo `/pessoal:gravar`.

São três operações:
- **Verificar**: conferir cada memória contra o que aconteceu de verdade nas conversas e no disco.
- **Organizar**: juntar duplicatas, apagar o que venceu, manter os índices curtos.
- **Enriquecer**: registrar o que se repete e ainda não está escrito.

O `/pessoal:consolidar` olha o **dia** (diário e git) e alimenta áreas, projetos e tarefas. O `/pessoal:sonhar` olha a **semana inteira de conversas** e cuida das memórias e regras de comportamento do Claude. Um não substitui o outro.

Argumento opcional: número de dias (padrão 7). Ex.: `/pessoal:sonhar 14`.

## Etapa 0 — Verificar conflito

Se já existir `[vault]/_pendente-sonho.md`, avise, resuma o que está nele e sugira `/pessoal:gravar` ou `/pessoal:descartar`. Pare.

## Etapa 1 — Extrair as conversas

```bash
python3 -I "${CLAUDE_SKILL_DIR}/scripts/extrair-conversas.py" [dias] "${TMPDIR:-/tmp}/pessoal-sonhar/falas.md"
```

(No Windows, use `py -I` e uma pasta temporária do `%TEMP%`.)

O arquivo traz, por projeto e por sessão, cada mensagem sua com o fim da resposta anterior do Claude (contexto de correções). Conteúdo colado aparece só como `[colado: N caracteres]`. Leia o arquivo inteiro, pulando os projetos de `sonhar_ignorar`. Se precisar do detalhe de uma conversa, abra o `.jsonl` da sessão em `~/.claude/projects/<projeto>/<sessão>.jsonl` (os 8 primeiros caracteres do nome estão no cabeçalho da sessão).

O Claude Code apaga transcrições antigas (`cleanupPeriodDays` no `~/.claude/settings.json`, 30 dias por padrão). Se o período pedido for maior que esse prazo, avise.

## Etapa 2 — Ler as memórias e regras atuais

- `~/.claude/CLAUDE.md` (regras globais)
- `[vault]/CLAUDE.md`
- Para cada `~/.claude/projects/*/memory/` (menos os de `sonhar_ignorar`): o `MEMORY.md` e todos os arquivos de memória.
- `CLAUDE.md` da raiz de cada repositório que teve conversa no período, só para saber o que já está escrito lá.

## Etapa 3 — Analisar

### Verificar (memória contra realidade)
Para cada memória:
- **Venceu?** Datas que já passaram ("até dia 20", "expira dia 14"), tarefas que as conversas mostram concluídas, estados que mudaram.
- **Ainda existe?** Arquivo, pasta, comando, flag ou repositório citado: confira no disco (`ls`, `grep`). Memória que aponta para algo que sumiu está errada.
- **Foi contrariada?** Uma conversa recente mostra você decidindo o oposto, ou corrigindo o Claude que seguiu a memória.
- Proponha **corrigir** (com o texto novo) ou **apagar**.

### Organizar
- Duas memórias sobre o mesmo assunto, no mesmo projeto ou em projetos diferentes: propor juntar em uma, dizendo qual fica.
- `MEMORY.md` acima de ~150 linhas, ou com linhas longas demais: propor encurtar (só as primeiras 200 linhas / 25 KB entram no contexto).
- Linha do índice sem arquivo, arquivo sem linha no índice, `[[link]]` para memória que não existe: listar.
- Memória que é só histórico (já está no git ou no vault) e não muda o comportamento: propor apagar.

### Enriquecer
Procure nas falas:
- **Correções**: "não", "já falei", "de novo", "não é isso", "eu pedi", mudança de rumo depois de uma resposta, retrabalho pedido.
- **Aprovações**: quando você aceitou de primeira um jeito de fazer que não era óbvio ("perfeito", "assim mesmo"). Isso também vira regra.
- **Preferências repetidas**: formato, tom, lugar de arquivos, ferramentas, o que você sempre pede para conferir.

Para cada padrão:
- Aconteceu **2 vezes ou mais**, ou **1 vez com cobrança explícita** ("já falei")? Então vale memória. Uma vez só, sem cobrança, vai para "Observações".
- Já existe memória sobre isso? Se sim, e o erro se repetiu mesmo assim, a memória atual não está funcionando: proponha reescrevê-la (mais clara, com o caso concreto), não criar outra.
- Aconteceu em **mais de um projeto**, ou vale para qualquer trabalho? Proponha **promover** ao `~/.claude/CLAUDE.md` global (curto, uma linha) e apagar as cópias locais.
- Nova memória segue o formato do sistema: frontmatter (`name`, `description`, `metadata.type`), o fato, **Why:** com o caso concreto (data, projeto, o que aconteceu) e **How to apply:**.

### Como escrever as regras
- Diga **para que** serve a regra e o caso que a originou. Evite regras rígidas de procedimento ("sempre faça X antes de Y") quando o motivo já orienta: regra rígida demais piora o resultado.
- O caso concreto é o que mais ensina. Toda regra nova ou reescrita leva pelo menos um.
- Quando duas regras podem brigar, diga qual vence.

## Etapa 4 — Gerar `_pendente-sonho.md`

Salve em `[vault]/_pendente-sonho.md`:

```
---
data: YYYY-MM-DD
status: pendente
tipo: sonho
periodo: YYYY-MM-DD a YYYY-MM-DD
sessoes: N
mensagens: N
---
# Sonho pendente — YYYY-MM-DD

## Resumo
[3 a 5 linhas: o que mais se repetiu na semana, quantas mudanças propostas]

## 1. Corrigir
### `<caminho completo do arquivo de memória>`
- Problema: [venceu / sumiu / foi contrariada]
- Evidência: [sessão, data, trecho curto da fala ou resultado do ls/grep]
- Texto novo:
  ```
  [conteúdo completo novo do arquivo ou do trecho]
  ```

## 2. Apagar
- `<caminho>` — [motivo + evidência]

## 3. Juntar
- `<fica>` ← `<some>` — [texto final da que fica]

## 4. Novas memórias
### `<caminho do arquivo novo>`
- Evidência: [ocorrências com sessão e data]
- Conteúdo:
  ```
  [arquivo completo, com frontmatter]
  ```
- Linha para o MEMORY.md: `- [Título](arquivo.md) — gancho`

## 5. Promover ao global (`~/.claude/CLAUDE.md`)
- Linha nova: [texto]
- Evidência: [projetos e datas]
- Apagar depois: [memórias locais que ficam redundantes]

## 6. Índices
- [ajustes em MEMORY.md: linhas a tirar, encurtar, links quebrados]

## 7. Observações (sem ação)
- [padrões vistos uma vez só, para conferir no próximo sonho]

---
Aprovar tudo: /pessoal:gravar
Aprovar em parte: apague do arquivo os itens que não quer e rode /pessoal:gravar
Descartar: /pessoal:descartar
```

Seções vazias ficam com "Nada nesta semana."

## Regras

- **Só com evidência.** Todo item cita a sessão e a data, ou o comando que provou. Sem evidência, não entra.
- **Segredos nunca.** Se uma conversa tem senha, token, chave, CPF ou dado bancário, não copie o trecho; descreva ("token impresso no chat").
- **Não aplique nada.** Este comando só escreve o `_pendente-sonho.md`.
- No fim, apague o arquivo de falas: `rm -rf "${TMPDIR:-/tmp}/pessoal-sonhar"`.

## Etapa 5 — Avisar

Mostre: período, sessões e mensagens lidas, quantos itens por seção, os 3 padrões mais fortes em uma linha cada, e o próximo passo (revisar no Obsidian, depois `/pessoal:gravar` ou `/pessoal:descartar`).
