---
name: bomdia
description: Resumo da manhã, no terminal — e-mails que chegaram, agenda de hoje e de amanhã, e os cartões do quadro de tarefas que pedem atenção hoje. Triagem de e-mail só segundo as regras que você escreveu; nada é enviado.
disable-model-invocation: true
---

Leia o arquivo de configuração em `~/.claude/pessoal-config.json` (no Windows: `%USERPROFILE%\.claude\pessoal-config.json`). Se ele não existir, use `~/.claude/memoria-config.json`, o nome da época em que o plugin se chamava `memoria`.

O arquivo contém:
- `vault`: caminho local do vault
- `fuso` (opcional): fuso horário, ex.: `America/Sao_Paulo`. Se faltar, use o do sistema.
- `bomdia_regras` (opcional): nota do vault, relativa à raiz, com as regras de triagem de e-mail. A nota diz o que vai direto para a lixeira, que marcador cada tipo de e-mail recebe e o que fica na caixa de entrada.

Resposta curta, no terminal, na língua do usuário. Não gere página nem artifact. Avise que leva um minuto e faça as buscas em paralelo.

## 1. E-mails (conector de e-mail, se houver)

- Busque o que chegou na caixa de entrada nos últimos 2 dias e os não lidos de qualquer data.
- **Com `bomdia_regras`:** aplique a nota.
  - O que ela manda jogar fora vai para a lixeira; diga quantos foram.
  - O que ela manda guardar recebe o marcador e sai da caixa de entrada.
  - Na dúvida, deixe na caixa e pergunte.
- **Sem `bomdia_regras`:** não mexa em nada, só liste.
- O que pede resposta ou ação fica na caixa: uma linha por e-mail, com remetente, assunto e o que ele pede.
- Cruze com a coluna **Aguardando** do `[vault]/tarefas.md`. Se chegou resposta de algo que o usuário espera, destaque no topo.
- Nunca envie, responda nem encaminhe e-mail sem o ok do usuário, mensagem por mensagem.

## 2. Agenda (conector de calendário, se houver)

- Eventos de hoje e de amanhã: horário, título, com quem e link da reunião.
- Uma reunião de amanhã que pede preparo hoje vira item de atenção. Se houver nota do projeto no vault, cite com o caminho.
- Sem conector de calendário: diga em uma linha que ele pode ser ligado pelo `/mcp` e siga sem a agenda.

## 3. Quadro (`[vault]/tarefas.md`)

- Das colunas de prazo curto (ex.: Urgente, Esta semana), traga só os cartões com data de hoje ou de amanhã, ou com prazo vencido. Uma linha por cartão, sem copiar o cartão inteiro.
- Não mova nem edite cartão. Se um e-mail resolveu algo do quadro, sugira a mudança e espere o ok.

## Formato da resposta

1. **Destaque:** no máximo 3 itens, o que não pode esperar.
2. **Agenda:** hoje e amanhã.
3. **E-mails:** os que pedem ação, o que foi arquivado (contagem por marcador) e o que foi para a lixeira (contagem).
4. **Do quadro para hoje.**

Sem preâmbulo.
