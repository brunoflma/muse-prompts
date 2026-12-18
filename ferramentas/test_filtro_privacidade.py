#!/usr/bin/env python3
"""Casos sintéticos do filtro: nenhum dado real, só exemplos inventados."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from filtro_privacidade import verificar

TERMOS = ["Nome Inventado", "Projeto Secreto X"]

CASOS = [
    ("limpo", "Monte uma rotina diária de resumo dos meus e-mails, sem enviar nada sem minha aprovação.", []),
    ("nome-da-lista", "Rotina criada para Nome Inventado revisar a caixa de entrada.", ["termo-da-lista-local"]),
    ("projeto-interno", "Integre com o Projeto Secreto X toda manhã.", ["termo-da-lista-local"]),
    ("email", "Avise em pessoa@exemplo.com quando terminar.", ["email"]),
    ("telefone", "Ligue para (11) 98765-4321 se falhar.", ["telefone"]),
    ("cpf", "Use o documento 123.456.789-09 no cadastro.", ["cpf"]),
    ("caminho-windows", r"Leia D:\Projetos\arquivo.txt antes.", ["caminho-windows"]),
    ("caminho-pessoal", "Leia /home/usuario/notas.md antes.", ["caminho-unix-pessoal"]),
    ("ip", "Conecte em 192.168.0.10 para conferir.", ["ip"]),
    ("url-interna", "Abra https://maquina.exemplo.ts.net/painel", ["url-interna"]),
    ("segredo", "Use token=abc123exemplo para autenticar.", ["segredo-atribuido"]),
    ("token-github", "Chave ghp_" + "A" * 24 + " no arquivo.", ["token-github"]),
    ("chave-privada", "-----BEGIN PRIVATE KEY-----", ["chave-privada"]),
]

falhas = 0
for nome, texto, esperado in CASOS:
    obtido = verificar(texto, TERMOS)
    ok = all(e in obtido for e in esperado) and (bool(esperado) == bool(obtido))
    print(f"{'ok' if ok else 'FALHOU'} {nome}: {obtido or 'liberado'}")
    falhas += 0 if ok else 1

print(f"{len(CASOS) - falhas}/{len(CASOS)} casos")
sys.exit(1 if falhas else 0)
