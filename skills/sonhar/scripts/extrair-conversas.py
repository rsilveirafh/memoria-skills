#!/usr/bin/env python3
"""Extrai das transcrições do Claude Code as falas do usuário dos últimos N dias.

Uso: python3 -I extrair-conversas.py [dias=7] [saida.md]

Para cada mensagem digitada por ele, guarda também o fim da resposta anterior
do Claude, para dar contexto a correções ("não, assim não", "já deixei claro").
Corta conteúdo colado, lembretes do sistema e resultados de ferramenta.
Base do /memoria:sonhar. Só biblioteca padrão; roda em Linux, macOS e Windows.
"""
import json
import re
import sys
import time
from datetime import datetime
from pathlib import Path

DIAS = float(sys.argv[1]) if len(sys.argv) > 1 else 7
SAIDA = Path(sys.argv[2]) if len(sys.argv) > 2 else None
RAIZ = Path.home() / ".claude" / "projects"
LIMITE = time.time() - DIAS * 86400

RE_LEMBRETE = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
RE_COLADO = re.compile(r"<pasted_content[^>]*>(.*?)</pasted_content[^>]*>", re.S)
RE_TAGS = re.compile(r"</?(command-[a-z-]+|local-command-[a-z-]+)>")


def limpar(texto: str) -> str:
    texto = RE_LEMBRETE.sub("", texto)
    texto = RE_COLADO.sub(lambda m: f"[colado: {len(m.group(1))} caracteres]", texto)
    texto = RE_TAGS.sub("", texto)
    return texto.strip()


def texto_de(conteudo) -> str:
    if isinstance(conteudo, str):
        return conteudo
    if isinstance(conteudo, list):
        partes = [c.get("text", "") for c in conteudo
                  if isinstance(c, dict) and c.get("type") == "text"]
        return "\n".join(partes)
    return ""


def eh_ruido(t: str) -> bool:
    return (not t
            or t.startswith("[Request interrupted")
            or t.startswith("Caveat:")
            or t.startswith("This session is being continued")
            or t.startswith("<local-command-stdout>"))


# O Claude Code nomeia a pasta de cada projeto pelo caminho com "-" no lugar de "/" e "."
PREFIXO_HOME = re.sub(r"[^A-Za-z0-9]", "-", str(Path.home()))


def projeto_legivel(pasta: str) -> str:
    if pasta.startswith(PREFIXO_HOME):
        return "~/" + pasta[len(PREFIXO_HOME):].lstrip("-") if pasta != PREFIXO_HOME else "~"
    return pasta


saida = []
total = 0
for pasta in sorted(p for p in RAIZ.iterdir() if p.is_dir()):
    arquivos = sorted((f for f in pasta.glob("*.jsonl") if f.stat().st_mtime >= LIMITE),
                      key=lambda f: f.stat().st_mtime)
    blocos = []
    for arq in arquivos:
        falas, ultima_resposta = [], ""
        for linha in arq.open(encoding="utf-8", errors="replace"):
            try:
                d = json.loads(linha)
            except json.JSONDecodeError:
                continue
            if d.get("isSidechain") or d.get("isMeta"):
                continue
            msg = d.get("message") if isinstance(d.get("message"), dict) else {}
            if d.get("type") == "assistant":
                t = texto_de(msg.get("content")).strip()
                if t:
                    ultima_resposta = t
            elif d.get("type") == "user" or (
                    d.get("type") == "attachment"
                    and (d.get("attachment") or {}).get("type") == "queued_command"
                    and "human" in str((d.get("attachment") or {}).get("origin", ""))):
                # mensagem digitada no meio de uma resposta do Claude vem como anexo "queued_command"
                if d.get("type") == "attachment":
                    t = limpar(str(d["attachment"].get("prompt", "")))
                    t = f"(no meio da resposta) {t}" if t else t
                else:
                    t = limpar(texto_de(msg.get("content")))
                if eh_ruido(t):
                    continue
                ts = d.get("timestamp", "")[:16].replace("T", " ")
                contexto = ultima_resposta[-300:].replace("\n", " ") if ultima_resposta else ""
                falas.append((ts, t[:1500], contexto))
                ultima_resposta = ""
        if falas:
            data = datetime.fromtimestamp(arq.stat().st_mtime).strftime("%Y-%m-%d")
            blocos.append(f"### sessão {arq.stem[:8]} (última atividade {data})\n")
            for ts, t, ctx in falas:
                if ctx:
                    blocos.append(f"> Claude (fim da resposta anterior): …{ctx}\n")
                blocos.append(f"**{ts} Você:** {t}\n")
                total += 1
    if blocos:
        saida.append(f"## {projeto_legivel(pasta.name)}\n")
        saida.extend(blocos)

cabecalho = f"# Suas falas nos últimos {DIAS:g} dias ({total} mensagens)\n\n"
texto = cabecalho + "\n".join(saida)
if SAIDA:
    SAIDA.parent.mkdir(parents=True, exist_ok=True)
    SAIDA.write_text(texto, encoding="utf-8")
    print(f"{total} mensagens em {SAIDA} ({len(texto)//1000} mil caracteres)")
else:
    print(texto)
