import os
import platform
import urllib.request

arch = platform.machine()

url = (
    "https://github.com/HeyYunari/tgfilestream-release"
    f"/releases/download/nightly/tgfilestream-linux-{arch}"
)

print(f"Downloading: {url}", flush=True)
urllib.request.urlretrieve(url, "tgfilestream")
print("Download completed.", flush=True)

os.chmod("tgfilestream", 0o755)
print("Binary ready.", flush=True)