import urllib.request, time

urls = [
    "https://firebasestorage.googleapis.com/v0/b/controle-financeiro-20b67.firebasestorage.app/o/lojaOnline%2FOgAeD1qzMtdJSLeU8DYUewyL8qh1%2Fprodutos%2Flprod_1779146436644%2Ffoto.jpg?alt=media",
    "https://firebasestorage.googleapis.com/v0/b/controle-financeiro-20b67.firebasestorage.app/o/lojaOnline%2FOgAeD1qzMtdJSLeU8DYUewyL8qh1%2Fprodutos%2Flprod_1779149569853%2Ffoto.jpg?alt=media",
    "https://firebasestorage.googleapis.com/v0/b/controle-financeiro-20b67.firebasestorage.app/o/lojaOnline%2FOgAeD1qzMtdJSLeU8DYUewyL8qh1%2Fprodutos%2Flprod_1779149828782%2Ffoto.jpg?alt=media",
]

for i, url in enumerate(urls):
    try:
        req = urllib.request.Request(url)
        with urllib.request.urlopen(req, timeout=30) as r:
            print(i, "OK status", r.status, "bytes", len(r.read()))
    except Exception as e:
        print(i, "FAIL", e)
    time.sleep(1)
