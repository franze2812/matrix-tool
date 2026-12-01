import json, urllib.request, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed

RTDB = "https://controle-financeiro-20b67-default-rtdb.firebaseio.com"
R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"

def http(url, method="GET", data=None, headers=None):
    req = urllib.request.Request(url, data=data, method=method, headers=headers or {})
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()

def http_retry(url, method="GET", data=None, headers=None, tentativas=4):
    ultimo_erro = None
    for i in range(tentativas):
        try:
            return http(url, method=method, data=data, headers=headers)
        except Exception as e:
            ultimo_erro = e
            time.sleep(0.5 * (i + 1))
    raise ultimo_erro

print("Baixando lojaOnline.json...")
status, body = http(RTDB + "/lojaOnline.json")
data = json.loads(body)

fila = []
for uid, loja in (data or {}).items():
    produtos = (loja or {}).get("produtos") or {}
    for pid, p in produtos.items():
        if not p:
            continue
        for campo in ("foto_url", "foto2_url"):
            url = p.get(campo)
            if url and "firebasestorage" in url:
                fila.append((uid, pid, campo, url))

print("Total na fila:", len(fila))
if len(sys.argv) > 1 and sys.argv[1] == "teste":
    fila = fila[:8]
    print("Modo teste:", len(fila), "itens")

def migrar_um(item):
    uid, pid, campo, url_antiga = item
    nome_arq = "foto2.jpg" if campo == "foto2_url" else "foto.jpg"
    caminho = "lojaOnline/" + uid + "/produtos/" + pid + "/" + nome_arq
    try:
        status, img_bytes = http_retry(url_antiga)
        status2, _ = http_retry(R2_WORKER + "/" + caminho, method="PUT", data=img_bytes,
                                 headers={"Content-Type": "image/jpeg", "X-Upload-Key": R2_KEY})
        nova_url = R2_WORKER + "/" + caminho
        status3, _ = http_retry(RTDB + "/lojaOnline/" + uid + "/produtos/" + pid + "/" + campo + ".json",
                                 method="PUT", data=json.dumps(nova_url).encode())
        return (item, True, None)
    except Exception as e:
        return (item, False, str(e))

ok, falhas = 0, 0
erros = []
with ThreadPoolExecutor(max_workers=2) as ex:
    futs = [ex.submit(migrar_um, it) for it in fila]
    for i, fut in enumerate(as_completed(futs)):
        item, sucesso, erro = fut.result()
        if sucesso:
            ok += 1
        else:
            falhas += 1
            erros.append((item, erro))
        if (i + 1) % 20 == 0 or (i + 1) == len(fila):
            print("Progresso:", i + 1, "/", len(fila), "ok=", ok, "falhas=", falhas)

print("FIM: ok=", ok, "falhas=", falhas)
for item, erro in erros[:10]:
    print("ERRO:", item, "->", erro)
