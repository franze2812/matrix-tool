import json, subprocess, urllib.request, sys, time

RTDB = "https://controle-financeiro-20b67-default-rtdb.firebaseio.com"
R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"

TOKEN = subprocess.check_output(
    ["gcloud", "auth", "print-access-token"], text=True
).strip()


def http(url, method="GET", data=None, headers=None):
    h = {"User-Agent": UA}
    if headers:
        h.update(headers)
    req = urllib.request.Request(url, data=data, method=method, headers=h)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.status, r.read()


def http_retry(url, method="GET", data=None, headers=None, tentativas=5):
    ultimo_erro = None
    for i in range(tentativas):
        try:
            return http(url, method=method, data=data, headers=headers)
        except Exception as e:
            ultimo_erro = e
            time.sleep(1.5 * (i + 1))
    raise ultimo_erro


print("Baixando lojaOnline.json...")
status, body = http(RTDB + "/lojaOnline.json?access_token=" + TOKEN)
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

ok, falhas = 0, 0
erros = []

for i, item in enumerate(fila):
    uid, pid, campo, url_antiga = item
    nome_arq = "foto2.jpg" if campo == "foto2_url" else "foto.jpg"
    # Prefixo correto exigido pelo Worker do R2: tem que começar com "usuarios/{uid}/"
    caminho = "usuarios/" + uid + "/lojaOnline/produtos/" + pid + "/" + nome_arq
    etapa = "download"
    try:
        _, img_bytes = http_retry(url_antiga)
        time.sleep(0.2)
        etapa = "upload-r2"
        _, _ = http_retry(R2_WORKER + "/" + caminho, method="PUT", data=img_bytes,
                           headers={"Content-Type": "image/jpeg", "X-Upload-Key": R2_KEY})
        nova_url = R2_WORKER + "/" + caminho
        etapa = "salvar-banco"
        _, _ = http_retry(RTDB + "/lojaOnline/" + uid + "/produtos/" + pid + "/" + campo + ".json?access_token=" + TOKEN,
                           method="PUT", data=json.dumps(nova_url).encode())
        ok += 1
    except Exception as e:
        falhas += 1
        erros.append((etapa, item, str(e)))
    time.sleep(0.2)
    if (i + 1) % 20 == 0 or (i + 1) == len(fila):
        print("Progresso:", i + 1, "/", len(fila), "ok=", ok, "falhas=", falhas)

print("FIM: ok=", ok, "falhas=", falhas)
for etapa, item, erro in erros[:15]:
    print("ERRO em", etapa, ":", item, "->", erro)
