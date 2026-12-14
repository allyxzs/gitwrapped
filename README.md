# 🎁 GitWrapped 1.2.1

![versão](https://img.shields.io/badge/vers%C3%A3o-1.2.1-f2a0a5)
![idioma](https://img.shields.io/badge/idioma-pt--BR-f2a0a5)
![dependências](https://img.shields.io/badge/depend%C3%AAncias-zero-f2a0a5)
![CI](https://github.com/allyxzs/gitwrapped/actions/workflows/ci.yml/badge.svg)

**Sua retrospectiva do ano no GitHub, estilo Wrapped.** Digite qualquer username, escolha o ano (2015–2026) e o GitWrapped gera na hora: linguagens que você mais usou, repositórios em destaque, minutos trabalhados (estimativa), seu “gênero favorito” e um card final compartilhável pra baixar em PNG.

👉 **Use agora:** https://allyxzs.github.io/gitwrapped/
👉 **Exemplo direto:** https://allyxzs.github.io/gitwrapped/?user=allyxzs&year=2026

![Demonstração do GitWrapped](assets/demo.gif)

## ✨ O que ele mostra

- **Capa** com a sua foto no quadrado central, nome, seguidores e total de repositórios públicos analisados
- **Card nº 1**: foto circular, sua linguagem mais usada em tamanho gigante, faixa lateral em degradê com texto vertical, % dos repos e estrelas
- **Sua idade de dev**: anos de conta no GitHub em número gigante sobre ondas holográficas
- **Top 5 repositórios em bolhas** circulares de tamanhos decrescentes
- **Gêneros mais codados**: top linguagens em verde-limão com linhas divisórias
- **Repositório estrela do ano**: foto quadrada grande, mês de criação e estrelas
- **Top 5 linguagens** do ano, com barras animadas crescendo em cascata
- **Minutos trabalhados** com contador animado, repos criados/ativos, estrelas e forks
- **Gênero favorito**: sua linguagem dominante no ano
- **Card oficial** em duas colunas (linguagens × repositórios) + minutos + gênero, com a **sua foto no quadrado central** no topo — baixe em **PNG** ou copie o link compartilhável `?user=...&year=...`

🌐 **21 idiomas:** português (Brasil e Portugal), English, español, 简体中文（普通话）, 繁體中文， 日本語， 한국어, Русский, Deutsch, Français, Italiano, فارسی (RTL), Bosanski, Hrvatski, Slovenčina, Dansk, Ελληνικά, Magyar, Gaeilge e Latina — seletor no topo, persistindo na URL (`?lang=ja`, combinável com `?user=&year=`); todas as telas, card, erros e download traduzidos.

Navegação tipo stories: botões, setas do teclado, espaço ou deslize no toque, com barra de progresso, transições com slide/flip e física suave, elementos em cascata e parallax sutil com o mouse. Fundo holográfico animado, texto rosa/salmão com a logo própria do GitWrapped.

| Capa | Card nº 1 | Idade de dev |
|---|---|---|
| ![Capa](assets/print-1-capa.png) | ![Card nº 1](assets/print-5-numero1.png) | ![Idade de dev](assets/print-6-idade.png) |

| Linguagens | Card final |
|---|---|
| ![Linguagens](assets/print-2-linguagens.png) | ![Card](assets/print-3-card.png) |

## 🔎 Como funciona

Tudo roda no navegador, em um único `index.html` sem dependências. Os dados vêm da **API pública do GitHub** (`/users/{username}` e `/users/{username}/repos`), sem login e sem token — só dados públicos de qualquer pessoa.

- Linguagens: contadas pela linguagem principal dos repositórios com push no ano escolhido
- Repositórios em destaque: ordenados por estrelas, depois tamanho, entre os ativos no ano
- Forks de projetos de terceiros ficam fora dos rankings, das linguagens, dos contadores e dos minutos estimados — eles entram só no total de repositórios públicos analisados na capa (se todos os repositórios forem forks, eles são usados para o Wrapped não ficar vazio)
- São analisados até 300 repositórios públicos (3 páginas da API), dos mais recentes para os antigos

## ⚠️ Limites honestos

- **Rate limit:** a API pública sem autenticação permite 60 requisições/hora por IP. Cada Wrapped usa de 2 a 4; se bater o limite, a página avisa e é só esperar um pouco.
- **Minutos trabalhados é estimativa**, não medição: 90 min por repositório criado no ano + 30 min por repositório com push no ano. O GitHub não mede seu tempo de código.
- Só entram **dados públicos**; repositórios privados e contribuições em repos de terceiros não aparecem.
- Usuários com mais de 300 repositórios públicos têm a análise limitada aos 300 com push mais recente.

## 🧪 Verificação

`verify.py` roda 45 checks em Chrome headless com a API do GitHub mockada por fixtures realistas: formulário, geração das 10 telas, card nº 1, idade de dev, bolhas, gêneros, repo estrela, contadores, card, download em PNG, URL compartilhável, 21 idiomas com chaves completas (amostra + RTL do persa), fork de terceiro fora dos rankings e dos contadores, sem overflow a 390px, usuário inexistente e rate limit tratados. A API real também foi conferida separadamente.

Feito no Brasil 🇧🇷 💜

## 🌐 English

**GitWrapped** turns any GitHub username + year (2015–2026) into a Wrapped-style retrospective: top languages, standout repositories, estimated minutes worked, favorite genre and a shareable final card with your photo in the center square, downloadable as PNG. Use the language selector at the top (21 languages); the language persists in the URL (`?lang=en`). Public GitHub API only, no login; “minutes worked” is a labeled estimate.

![Final card in English](assets/print-4-card-en.png)

## 🌐 Español

**GitWrapped** convierte cualquier username de GitHub + año (2015–2026) en una retrospectiva estilo Wrapped: lenguajes principales, repositorios destacados, minutos trabajados estimados, género favorito y una tarjeta final para compartir con tu foto en el cuadrado central, descargable en PNG. Usa el selector de idioma arriba (21 idiomas); el idioma persiste en la URL (`?lang=es`). Solo API pública de GitHub, sin login; los “minutos trabajados” son una estimación señalada.
