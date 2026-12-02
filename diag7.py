import urllib.request

R2_WORKER = "https://curly-morning-6837.fr-far18.workers.dev"
R2_KEY = "cfpro_up_9f3k7x2026"
UA = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
UID = "QDbEBjYB1VRQlfCazYcc07gdOy62"

candidatos = [
    f"usuarios/{UID}/_diag.txt",
    f"usuarios/{UID}/estoque/_diag.txt",
    f"usuarios/{UID}/estoque/abc123/foto.jpg",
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
            print(caminho, "-> OK", r.status, r.read()[:150])
    except urllib.error.HTTPError as e:
        print(caminho, "-> HTTPError", e.code, e.read()[:150])
    except Exception as e:
        print(caminho, "-> ERRO", type(e).__name__, e)
