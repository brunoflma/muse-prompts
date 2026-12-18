#!/usr/bin/env python3
"""Filtro de privacidade do muse-prompts.

Barra publicação de candidato que contenha nome próprio ou projeto interno
(lista local, fora do repositório público), endereço, e-mail, telefone,
documento, caminho local, URL interna ou padrão de segredo/token.

Uso: filtro_privacidade.py <arquivo> [--denylist <arquivo>]
Saída 0 = liberado; 1 = barrado (motivos no stdout, sem ecoar o valor);
2 = erro de uso/leitura.
"""
import re
import sys
from pathlib import Path

PADROES = [
    ("email", re.compile(r"\b[\w.+-]+@[\w-]+\.[\w.]+\b")),
    ("telefone", re.compile(r"(?:\+?55\s?)?(?:\(?\d{2}\)?\s?)?9?\d{4}[- ]\d{4}\b")),
    ("cpf", re.compile(r"\b\d{3}\.\d{3}\.\d{3}-\d{2}\b")),
    ("cnpj", re.compile(r"\b\d{2}\.\d{3}\.\d{3}/\d{4}-\d{2}\b")),
    ("caminho-windows", re.compile(r"\b[A-Za-z]:\\")),
    ("caminho-unix-pessoal", re.compile(r"/(?:home|Users)/[\w.-]+/")),
    ("ip", re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")),
    ("url-interna", re.compile(r"https?://[^\s\"')]*\.(?:ts\.net|local|internal)\b", re.I)),
    ("segredo-atribuido", re.compile(
        r"(?i)\b(?:api[_-]?key|token|secret|senha|password|passwd|bearer)\b\s*[:=]\s*\S+")),
    ("token-github", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{20,}\b")),
    ("token-generico", re.compile(r"\bsk-[A-Za-z0-9_-]{16,}\b")),
    ("chave-privada", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("jwt", re.compile(r"\beyJ[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{10,}\.[A-Za-z0-9_-]{5,}\b")),
    ("hex-longo", re.compile(r"\b[0-9a-fA-F]{40,}\b")),
]


def carregar_denylist(caminho):
    termos = []
    if caminho and Path(caminho).exists():
        for linha in Path(caminho).read_text(encoding="utf-8").splitlines():
            linha = linha.strip()
            if linha and not linha.startswith("#"):
                termos.append(linha)
    return termos


def verificar(texto, termos):
    motivos = []
    for termo in termos:
        if re.search(r"(?<!\w)" + re.escape(termo) + r"(?!\w)", texto, re.I):
            motivos.append("termo-da-lista-local")
            break
    for nome, padrao in PADROES:
        if padrao.search(texto):
            motivos.append(nome)
    return motivos


def main(argv):
    if len(argv) < 2:
        print("uso: filtro_privacidade.py <arquivo> [--denylist <arquivo>]")
        return 2
    alvo = Path(argv[1])
    denylist = None
    if "--denylist" in argv:
        i = argv.index("--denylist")
        if i + 1 < len(argv):
            denylist = argv[i + 1]
    if denylist is None:
        padrao = Path(__file__).resolve().parent.parent / ".filtro-denylist.local"
        denylist = str(padrao)
    try:
        texto = alvo.read_text(encoding="utf-8")
    except OSError as erro:
        print(f"erro ao ler candidato: {erro.__class__.__name__}")
        return 2
    motivos = verificar(texto, carregar_denylist(denylist))
    if motivos:
        print("BARRADO: " + ", ".join(motivos))
        return 1
    print("LIBERADO")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
