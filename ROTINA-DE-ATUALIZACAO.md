# Rotina de atualização do muse-prompts

A biblioteca se mantém viva com o mesmo rito de uma base de conhecimento:
o que funciona no dia a dia vira candidato, passa por filtro e entra;
o que foi descartado sai. Sem candidato real, nada novo é publicado.

## Como um prompt entra

1. **Candidato no fechamento.** Toda rotina nova ou corrigida gera um
   candidato generalizado em `candidatos/`: título, categoria existente,
   descrição curta e o texto do prompt em linguagem simples, sem nome
   próprio, sem projeto interno, sem endereço, sem segredo.
2. **Filtro de privacidade.** Antes de qualquer publicação, o candidato
   passa por `ferramentas/filtro_privacidade.py`, que barra nome próprio
   e projeto interno (lista local, fora do repositório público), e-mail,
   telefone, documento, caminho local, endereço de rede e padrão de
   token/segredo. Barrado não publica: volta para generalizar de novo.
3. **Revisão semanal.** No domingo à noite, junto da revisão do que foi
   adotado e descartado: candidato que provou uso entra ou atualiza um
   prompt existente; prompt de rotina descartada sai da biblioteca.
4. **Publicação direta após o filtro.** Commit no repositório, página
   conferida no ar depois da publicação. O mantenedor só é chamado se o
   filtro barrar um candidato ou se surgir categoria nova.

## Categorias

Memória e proteção · Trabalho e código · Rotina e informação ·
Compras e viagens. Categoria nova é decisão do mantenedor.

## Registro

`candidatos/REGISTRO.md` guarda a fila: candidato, origem genérica,
estado (aguardando, publicado, barrado, descartado) e data. Nada de
dado interno no registro: ele é público como o resto do repositório.
