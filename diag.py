import urllib.request
url = "https://firebasestorage.googleapis.com/v0/b/controle-financeiro-20b67.firebasestorage.app/o/lojaOnline%2FOgAeD1qzMtdJSLeU8DYUewyL8qh1%2Fprodutos%2Flprod_1779146436644%2Ffoto.jpg?alt=media"
req = urllib.request.Request(url)
try:
    with urllib.request.urlopen(req, timeout=30) as r:
        print("STATUS", r.status)
        print(r.read()[:500])
except urllib.error.HTTPError as e:
    print("HTTPERROR", e.code)
    print(e.read()[:1000])
except Exception as e:
    print("OTHER", e)
