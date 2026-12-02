import json, urllib.request

RTDB = "https://controle-financeiro-20b67-default-rtdb.firebaseio.com"
R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

url_antiga = "https://firebasestorage.googleapis.com/v0/b/controle-financeiro-20b67.firebasestorage.app/o/lojaOnline%2FOgAeD1qzMtdJSLeU8DYUewyL8qh1%2Fprodutos%2Flprod_1779146436644%2Ffoto.jpg?alt=media"
caminho = "lojaOnline/OgAeD1qzMtdJSLeU8DYUewyL8qh1/produtos/lprod_1779146436644/_diag_teste.jpg"

print("== ETAPA 1: download do firebasestorage ==")
try:
    req = urllib.request.Request(url_antiga, headers={"User-Agent": UA})
    with urllib.request.urlopen(req, timeout=30) as r:
        img_bytes = r.read()
    print("OK, bytes:", len(img_bytes))
except Exception as e:
    print("FALHOU:", e)
    raise SystemExit(1)

print("== ETAPA 2: upload pro R2 worker ==")
try:
    req = urllib.request.Request(
        R2_WORKER + "/" + caminho,
        data=img_bytes,
        method="PUT",
        headers={"User-Agent": UA, "Content-Type": "image/jpeg", "X-Upload-Key": R2_KEY},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
    print("OK, status:", r.status, "body:", body[:300])
except urllib.error.HTTPError as e:
    print("FALHOU HTTPError:", e.code, e.reason, "body:", e.read()[:500])
except Exception as e:
    print("FALHOU:", type(e).__name__, e)

print("== ETAPA 3: gravar no RTDB ==")
try:
    nova_url = R2_WORKER + "/" + caminho
    req = urllib.request.Request(
        RTDB + "/_diag_teste.json",
        data=json.dumps(nova_url).encode(),
        method="PUT",
        headers={"User-Agent": UA, "Content-Type": "application/json"},
    )
    with urllib.request.urlopen(req, timeout=30) as r:
        body = r.read()
    print("OK, status:", r.status, "body:", body[:300])
except urllib.error.HTTPError as e:
    print("FALHOU HTTPError:", e.code, e.reason, "body:", e.read()[:500])
except Exception as e:
    print("FALHOU:", type(e).__name__, e)
