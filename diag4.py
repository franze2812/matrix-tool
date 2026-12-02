import urllib.request

R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

candidatos = [
    "lojaOnline/OgAeD1qzMtdJSLeU8DYUewyL8qh1/produtos/lprod_1779146436644/_diag.jpg",
    "produtos/_diag.jpg",
    "_diag.jpg",
    "teste/_diag.jpg",
    "cfpro-produtos/_diag.jpg",
]

for caminho in candidatos:
    try:
        req = urllib.request.Request(
            R2_WORKER + "/" + caminho,
            data=b"abc",
            method="PUT",
            headers={"User-Agent": UA, "Content-Type": "text/plain", "X-Upload-Key": R2_KEY},
        )
        with urllib.request.urlopen(req, timeout=15) as r:
            print(caminho, "-> OK", r.status, r.read()[:200])
    except urllib.error.HTTPError as e:
        print(caminho, "-> HTTPError", e.code, e.read()[:200])
    except Exception as e:
        print(caminho, "-> ERRO", type(e).__name__, e)

# Também: listar rotas do worker, se ele responder algo em GET na raiz
try:
    req = urllib.request.Request(R2_WORKER + "/", headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=15) as r:
        print("GET raiz ->", r.status, r.read()[:300])
except urllib.error.HTTPError as e:
    print("GET raiz -> HTTPError", e.code, e.read()[:300])
except Exception as e:
    print("GET raiz -> ERRO", type(e).__name__, e)
