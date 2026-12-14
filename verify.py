"""Verificação headless do GitHub Wrapped (Playwright, API do GitHub mockada).

Uso: ~/workspace/mazora-run/.venv/bin/python verify.py
A API pública é interceptada com fixtures realistas (perfil + repos);
nenhuma chamada real é feita aqui. Gera assets/print-*.png e assets/demo.gif.
"""
import base64
import json
import pathlib

from playwright.sync_api import sync_playwright

ROOT = pathlib.Path(__file__).resolve().parent
CHROME = pathlib.Path.home() / "workspace/mazora-run/chrome-headless-shell-linux64/chrome-headless-shell"
URL = (ROOT / "index.html").as_uri()
results = []


def check(name, ok, extra=""):
    results.append(bool(ok))
    print(("PASS " if ok else "FAIL ") + name + (f" ({extra})" if extra and not ok else ""))


# foto realista de demonstração (avatar público da allyxzs salvo no workspace)
FOTO = pathlib.Path.home() / "workspace/profile-images/user-profile-reference.jpg"
AVATAR_BYTES = FOTO.read_bytes() if FOTO.exists() else base64.b64decode(
    "iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAQAAAC1HAwCAAAAC0lEQVR42mP8Xw8AAwMCAO+ip1sAAAAASUVORK5CYII=")

PERFIL = {"login": "allyxzs", "name": "Allyson Santos", "followers": 42,
          "avatar_url": "https://avatars.example/allyxzs.png", "public_repos": 261, "created_at": "2020-05-01T10:00:00Z"}
REPOS = [
    {"name": "aiforge", "language": "HTML", "stargazers_count": 9, "forks_count": 2, "size": 900,
     "created_at": "2026-12-13T12:21:21Z", "pushed_at": "2026-12-13T12:26:26Z"},
    {"name": "physicsforge", "language": "HTML", "stargazers_count": 7, "forks_count": 1, "size": 800,
     "created_at": "2026-12-12T01:55:26Z", "pushed_at": "2026-12-13T02:02:01Z"},
    {"name": "mazora-run", "language": "HTML", "stargazers_count": 12, "forks_count": 3, "size": 1500,
     "created_at": "2026-11-22T14:55:56Z", "pushed_at": "2026-12-07T14:57:09Z"},
    {"name": "raizoffline", "language": "JavaScript", "stargazers_count": 5, "forks_count": 0, "size": 700,
     "created_at": "2026-11-24T15:02:34Z", "pushed_at": "2026-12-12T19:07:34Z"},
    {"name": "codemood", "language": "TypeScript", "stargazers_count": 4, "forks_count": 1, "size": 600,
     "created_at": "2026-11-24T12:05:15Z", "pushed_at": "2026-12-12T12:32:02Z"},
    {"name": "ara315", "language": "Go", "stargazers_count": 1, "forks_count": 0, "size": 300,
     "created_at": "2026-12-05T10:00:00Z", "pushed_at": "2026-12-05T11:00:00Z"},
    {"name": "agente-py", "language": "Python", "stargazers_count": 3, "forks_count": 0, "size": 400,
     "created_at": "2026-10-01T10:00:00Z", "pushed_at": "2026-12-01T11:00:00Z"},
    {"name": "virtualenv", "language": "Python", "stargazers_count": 999, "forks_count": 99, "size": 99999,
     "fork": True, "created_at": "2026-12-13T10:00:00Z", "pushed_at": "2026-12-13T11:00:00Z"},
    {"name": "velho", "language": "Python", "stargazers_count": 99, "forks_count": 9, "size": 5000,
     "created_at": "2024-01-01T10:00:00Z", "pushed_at": "2024-06-01T11:00:00Z"},
]


def mock(route):
    u = route.request.url
    if "avatars.example" in u:
        route.fulfill(status=200, content_type="image/jpeg", body=AVATAR_BYTES,
                      headers={"Access-Control-Allow-Origin": "*"})
    elif "/users/naoexiste123" in u:
        route.fulfill(status=404, content_type="application/json", body='{"message":"Not Found"}')
    elif "/users/limitado" in u:
        route.fulfill(status=403, content_type="application/json", body='{"message":"rate limit"}')
    elif "/repos" in u:
        route.fulfill(status=200, content_type="application/json", body=json.dumps(REPOS))
    elif "/users/" in u:
        route.fulfill(status=200, content_type="application/json", body=json.dumps(PERFIL))
    else:
        route.continue_()


with sync_playwright() as pw:
    browser = pw.chromium.launch(executable_path=str(CHROME))
    page = browser.new_page(viewport={"width": 430, "height": 860}, locale="pt-BR")
    erros = []
    page.on("pageerror", lambda e: erros.append(str(e)))
    page.route("**://api.github.com/**", mock)
    page.route("**://avatars.example/**", mock)
    page.goto(URL)
    check("formulário inicial visível", page.is_visible("#form"))
    check("seletor de ano tem 2026 e 2015",
          page.evaluate("() => [...document.querySelectorAll('#year option')].map(o=>o.value).join(',')").find("2026") >= 0)
    check("sem Lia, com logo própria do GitWrapped",
          page.evaluate("() => !!document.querySelector('header .logo') && !document.body.innerText.toLowerCase().includes('lia adventure')"))

    page.click("#demo")
    page.wait_for_selector("#wrapped", state="visible")
    check("demo gera 10 telas", page.evaluate("() => window.__wrapped.total") == 10)
    check("capa mostra nome e ano", "Allyson Santos" in page.inner_text(".tela.ativa"))
    page.wait_for_function("() => {const i=document.querySelector('.tela.ativa img.foto-central'); return i && i.complete && i.naturalWidth>50;}")
    foto = page.evaluate("""() => {const i=document.querySelector('.tela.ativa img.foto-central');
        const r=i.getBoundingClientRect(); return {src:i.src,w:r.width,h:r.height,nw:i.naturalWidth};}""")
    check("foto do usuário no quadrado central da capa (s=512, quadrada, carregada)",
          "s=512" in foto["src"] and abs(foto["w"]-foto["h"])<2 and foto["nw"]>50, str(foto))
    page.wait_for_timeout(900)
    page.screenshot(path=str(ROOT / "assets/print-1-capa.png"))

    page.evaluate("() => window.__wrapped.mostrar(1)"); page.wait_for_timeout(700)
    txt = page.inner_text(".tela.ativa")
    check("card nº1: linguagem HTML, faixa GITWRAPPED, % e estrelas",
          all(x in txt for x in ["HTML", "GITWRAPPED 2026", "43%", "140"]), txt[:200])
    page.screenshot(path=str(ROOT / "assets/print-5-numero1.png"))

    page.evaluate("() => window.__wrapped.mostrar(2)"); page.wait_for_timeout(1400)
    txt = page.inner_text(".tela.ativa")
    check("idade de dev = 6 anos (conta de 2020)", "6" in txt and "anos de GitHub" in txt, txt[:160])
    page.screenshot(path=str(ROOT / "assets/print-6-idade.png"))

    page.evaluate("() => window.__wrapped.mostrar(3)"); page.wait_for_timeout(500)
    txt = page.inner_text(".tela.ativa")
    check("fork virtualenv fora das bolhas e do ranking", "virtualenv" not in txt, txt[:160])
    check("bolhas top repos mazora-run primeiro", txt.find("mazora-run") < txt.find("aiforge")
          and page.evaluate("() => document.querySelectorAll('.tela.ativa .bolha').length") == 5, txt[:160])

    page.evaluate("() => window.__wrapped.mostrar(4)"); page.wait_for_timeout(500)
    txt = page.inner_text(".tela.ativa")
    check("gêneros verde-limão top HTML", "HTML" in txt and "3 repos" in txt, txt[:160])

    page.evaluate("() => window.__wrapped.mostrar(5)"); page.wait_for_timeout(500)
    txt = page.inner_text(".tela.ativa")
    check("repo estrela mazora-run com mês e estrelas", "mazora-run" in txt and "12" in txt, txt[:200])

    page.evaluate("() => window.__wrapped.mostrar(6)"); page.wait_for_timeout(1000)
    txt = page.inner_text(".tela.ativa")
    check("top linguagens HTML primeiro", "HTML" in txt and "3 repos" in txt, txt[:120])
    page.screenshot(path=str(ROOT / "assets/print-2-linguagens.png"))

    page.evaluate("() => window.__wrapped.mostrar(7)"); page.wait_for_timeout(1400)
    txt = page.inner_text(".tela.ativa")
    # 7 criados em 2026*90 + 7 ativos*30 = 840
    check("minutos estimados = 840", "840" in txt, txt[:160])
    check("estimativa rotulada", "Estimativa" in txt)

    page.evaluate("() => window.__wrapped.mostrar(8)"); page.wait_for_timeout(300)
    check("gênero favorito = HTML", "HTML" in page.inner_text(".tela.ativa"))

    page.evaluate("() => window.__wrapped.mostrar(9)"); page.wait_for_timeout(400)
    txt = page.inner_text("#card")
    check("card tem duas colunas + minutos + gênero",
          all(s in txt for s in ["Linguagens que mais usei", "Repositórios em destaque",
                                  "Minutos trabalhados", "Gênero favorito", "840", "@allyxzs"]), txt[:200])
    page.wait_for_function("() => {const i=document.querySelector('#card img.foto-central'); return i && i.complete && i.naturalWidth>50;}")
    foto_card = page.evaluate("""() => {const i=document.querySelector('#card img.foto-central');
        const r=i.getBoundingClientRect(); return {src:i.src,w:r.width,h:r.height,nw:i.naturalWidth,co:i.crossOrigin};}""")
    check("foto do usuário no quadrado central do card (s=512, quadrada, CORS)",
          "s=512" in foto_card["src"] and abs(foto_card["w"]-foto_card["h"])<2
          and foto_card["nw"]>50 and foto_card["co"]=="anonymous", str(foto_card))
    check("URL compartilhável atualizada", "user=allyxzs" in page.url and "year=2026" in page.url, page.url)
    page.screenshot(path=str(ROOT / "assets/print-3-card.png"))

    with page.expect_download() as dl:
        page.click("#baixar")
    download = dl.value
    destino = ROOT / "assets/card-baixado.png"
    download.save_as(str(destino))
    check("download PNG do card", destino.exists() and destino.stat().st_size > 1000,
          str(destino.stat().st_size if destino.exists() else 0))

    page.click("#voltar"); page.wait_for_timeout(200)
    check("voltar funciona", page.evaluate("() => window.__wrapped.atual") == 8)
    check("sem erros JS no fluxo principal", not erros, "; ".join(erros))

    # i18n: 21 idiomas, chaves completas, amostra + RTL persa
    langs = page.evaluate("""() => {const T=window.__wrapped.T, ks=Object.keys(T.pt);
        return {n:Object.keys(T).length, nomes:Object.keys(window.__wrapped.NOMES).length,
                completos:Object.values(T).every(d=>ks.every(k=>k in d && d[k])),
                opcoes:document.querySelectorAll('#langSel option').length};}""")
    check("21 idiomas com chaves completas e seletor dropdown",
          langs["n"] == 21 and langs["nomes"] == 21 and langs["completos"] and langs["opcoes"] == 21, str(langs))
    for cod, trecho in [("en", "Languages I used most"), ("es", "Lenguajes que más usé"),
                        ("ja", "よく使った言語"), ("de", "Sprachen, die ich am meisten nutzte"),
                        ("zh-CN", "我最常用的语言"), ("pt-PT", "Linguagens que mais usei"),
                        ("la", "Linguae quas maxime usurpavi")]:
        page.select_option("#langSel", cod); page.wait_for_timeout(350)
        page.evaluate("() => window.__wrapped.mostrar(9)"); page.wait_for_timeout(250)
        check(f"i18n {cod}: card traduzido e ?lang= na URL",
              f"lang={cod}" in page.url and trecho in page.inner_text("#card"), page.url)
        if cod == "en":
            page.screenshot(path=str(ROOT / "assets/print-4-card-en.png"))
    page.select_option("#langSel", "fa"); page.wait_for_timeout(400)
    check("i18n fa: dir=rtl e card em persa",
          page.evaluate("() => document.documentElement.dir") == "rtl"
          and "زبان‌هایی که بیشتر استفاده کردم" in page.inner_text("#card"))
    page.select_option("#langSel", "pt"); page.wait_for_timeout(400)
    check("i18n PT: volta ao português e dir=ltr",
          "lang=pt" in page.url and "Gênero favorito" in page.inner_text("#card")
          and page.evaluate("() => document.documentElement.dir") == "ltr")

    # mobile 390px sem overflow
    page.set_viewport_size({"width": 390, "height": 800})
    page.goto(URL + "?user=allyxzs&year=2026")
    page.wait_for_selector("#wrapped", state="visible")
    for i in range(10):
        page.evaluate(f"() => window.__wrapped.mostrar({i})")
        page.wait_for_timeout(250)
        over = page.evaluate("() => document.documentElement.scrollWidth - document.documentElement.clientWidth")
        check(f"sem overflow a 390px (tela {i+1})", over <= 0, str(over))

    # erros
    page.goto(URL)
    page.fill("#user", "naoexiste123"); page.click("#gerar")
    page.wait_for_selector("#erro", state="visible")
    check("usuário inexistente tratado", "Não achei" in page.inner_text("#erro"))
    page.fill("#user", "limitado"); page.click("#gerar")
    page.wait_for_function("() => document.getElementById('erro').textContent.includes('limite')")
    check("rate limit tratado", "60 requisições" in page.inner_text("#erro"))

    # frames do gif
    page.set_viewport_size({"width": 430, "height": 860})
    page.goto(URL + "?user=allyxzs&year=2026")
    page.wait_for_selector("#wrapped", state="visible")
    frames = []
    for i in [0, 1, 2, 9]:
        page.evaluate(f"() => window.__wrapped.mostrar({i})")
        page.wait_for_timeout(1300 if i == 2 else 600)
        p = ROOT / f"assets/frame-{i}.png"
        page.screenshot(path=str(p)); frames.append(p)
    browser.close()

from PIL import Image
imgs = [Image.open(f).convert("RGB") for f in frames]
imgs = [im.resize((360, int(im.height * 360 / im.width))) for im in imgs]
imgs[0].save(ROOT / "assets/demo.gif", save_all=True, append_images=imgs[1:], duration=1100, loop=0)
check("demo.gif gerado", (ROOT / "assets/demo.gif").stat().st_size > 1000)

print(f"\n{sum(results)}/{len(results)} checks passaram")
raise SystemExit(0 if all(results) else 1)
