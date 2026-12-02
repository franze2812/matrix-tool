import urllib.request

R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
caminho = "lojaOnline/OgAeD1qzMtdJSLeU8DYUewyL8qh1/produtos/lprod_1779146436644/_diag_final.jpg"

h = {
    "Content-Type": "text/plain",
    "X-Upload-Key": R2_KEY,
    "User-Agent": UA,
    "Origin": "https://cfpro.app.br",
    "Referer": "https://cfpro.app.br/",
}
try:
    req = urllib.request.Request(R2_WORKER + "/" + caminho, data=b"abc", method="PUT", headers=h)
    with urllib.request.urlopen(req, timeout=15) as r:
        print("OK", r.status, r.read()[:200])
except urllib.error.HTTPError as e:
    print("HTTPError", e.code, e.read()[:300])
except Exception as e:
    print("ERRO", type(e).__name__, e)
