# 🎁 GitWrapped 1.0.0

![versão](https://img.shields.io/badge/vers%C3%A3o-1.0.0-f2a0a5)
![idioma](https://img.shields.io/badge/idioma-pt--BR-f2a0a5)
![dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-f2a0a5)
![CI](https://github.com/allyxzs/gitwrapped/actions/workflows/ci.yml/badge.svg)

**Sua retrospectiva do ano no GitHub, estilo Wrapped.** Digite qualquer username, escolha o ano (2015–2026) e o GitWrapped gera na hora: linguagens que você mais usou, repositórios em destaque, minutos trabalhados (estimativa), seu “gênero favorito” e um card final compartilhável pra baixar em PNG.

👉 **Use agora:** https://allyxzs.github.io/gitwrapped/
👉 **Exemplo direto:** https://allyxzs.github.io/gitwrapped/?user=allyxzs&year=2026

![Demonstração do GitWrapped](assets/demo.gif)

## ✨ O que ele mostra

- **Capa** com seu avatar, nome, seguidores e total de repositórios públicos analisados
- **Top 5 linguagens** do ano, com barras animadas crescendo em cascata
- **Top 5 repositórios em destaque** (por estrelas e tamanho, entre os com atividade no ano)
- **Minutos trabalhados** com contador animado, repos criados/ativos, estrelas e forks
- **Gênero favorito**: sua linguagem dominante no ano
- **Card oficial** em duas colunas (linguagens × repositórios) + minutos + gênero, com seu avatar no topo — baixe em **PNG** ou copie o link compartilhável `?user=...&year=...`

Navegação tipo stories: botões, setas do teclado, espaço ou deslize no toque, com barra de progresso, transições com slide/flip e física suave, elementos em cascata e parallax sutil com o mouse. Fundo holográfico animado, texto rosa/salmão e a mascote **Lia** em pixel art 16×16.

| Capa | Linguagens | Card final |
|---|---|---|
| ![Capa](assets/print-1-capa.png) | ![Linguagens](assets/print-2-linguagens.png) | ![Card](assets/print-3-card.png) |

## 🔎 Como funciona

Tudo roda no navegador, em um único `index.html` sem dependências. Os dados vêm da **API pública do GitHub** (`/users/{username}` e `/users/{username}/repos`), sem login e sem token — só dados públicos de qualquer pessoa.

- Linguagens: contadas pela linguagem principal dos repositórios com push no ano escolhido
- Repositórios em destaque: ordenados por estrelas, depois tamanho, entre os ativos no ano
- São analisados até 300 repositórios públicos (3 páginas da API), dos mais recentes para os antigos

## ⚠️ Limites honestos

- **Rate limit:** a API pública sem autenticação permite 60 requisições/hora por IP. Cada Wrapped usa de 2 a 4; se bater o limite, a página avisa e é só esperar um pouco.
- **Minutos trabalhados é estimativa**, não medição: 90 min por repositório criado no ano + 30 min por repositório com push no ano. O GitHub não mede seu tempo de código.
- Só entram **dados públicos**; repositórios privados e contribuições em repos de terceiros não aparecem.
- Usuários com mais de 300 repositórios públicos têm a análise limitada aos 300 com push mais recente.

## 🧪 Verificação

`verify.py` roda 24 checks em Chrome headless com a API do GitHub mockada por fixtures realistas: formulário, geração das 6 telas, navegação por botão/teclado, contadores, card, download em PNG, URL compartilhável, sem overflow a 390px, usuário inexistente e rate limit tratados. A API real também foi conferida separadamente.

Feito no Brasil 🇧🇷 com a Lia 💜
