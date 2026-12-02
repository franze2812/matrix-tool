import urllib.request

R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"
caminho = "lojaOnline/OgAeD1qzMtdJSLeU8DYUewyL8qh1/produtos/lprod_1779146436644/_diag_origin.jpg"

testes = [
    ("sem origin/referer", {}),
    ("com origin", {"Origin": "https://cfpro.app.br"}),
    ("com referer", {"Referer": "https://cfpro.app.br/"}),
    ("com origin+referer", {"Origin": "https://cfpro.app.br", "Referer": "https://cfpro.app.br/"}),
]

for nome, extra in testes:
    h = {"Content-Type": "text/plain", "X-Upload-Key": R2_KEY}
    h.update(extra)
    try:
        req = urllib.request.Request(R2_WORKER + "/" + caminho, data=b"abc", method="PUT", headers=h)
        with urllib.request.urlopen(req, timeout=15) as r:
            print(nome, "-> OK", r.status, r.read()[:150])
    except urllib.error.HTTPError as e:
        print(nome, "-> HTTPError", e.code, e.read()[:150])
    except Exception as e:
        print(nome, "-> ERRO", type(e).__name__, e)
