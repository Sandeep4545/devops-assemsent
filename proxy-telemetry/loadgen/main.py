import os, time, random, httpx

TARGETS = [t.strip() for t in os.environ.get("TARGETS","https://example.com").split(",") if t.strip()]
QPS = float(os.environ.get("QPS","1"))
DUR = int(os.environ.get("DURATION","0"))
VENDOR = os.environ.get("PROXY_VENDOR","vendor-a")
PROXY_CLUSTER = os.environ.get("PROXY_CLUSTER", VENDOR)

headers = {"x-proxy-cluster": PROXY_CLUSTER}
proxies = {
    "http": os.environ.get("HTTP_PROXY"),
    "https": os.environ.get("HTTPS_PROXY"),
}

client = httpx.Client(http2=True, headers=headers, proxies=proxies, timeout=10)

def one():
    url = random.choice(TARGETS)
    try:
        r = client.get(url)
        print(f"ok {r.status_code} {url}")
    except Exception as e:
        print(f"err {url} {e}")

interval = 1.0 / max(QPS, 0.1)
start = time.time()
while True:
    one()
    time.sleep(interval)
    if DUR and time.time() - start > DUR:
        break
