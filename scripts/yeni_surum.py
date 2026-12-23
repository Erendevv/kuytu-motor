"""CEF'in resmî listesinde daha yeni, uzun süreli destek alan kararlı bir sürüm varsa
CEF_VERSION dosyasına yazar. Kuytu'nun güncelleyicisiyle aynı kuralı izler: her dördüncü
ana sürüm (156, 160...), asla eskiye dönmez."""

import json
import os
import re
import sys
import urllib.request

LISTE = "https://cef-builds.spotifycdn.com/index.json"
BICIM = re.compile(r"(\d+)\.(\d+)\.(\d+)\+g[0-9a-f]+\+chromium-(\d+)(\.\d+){3}")


def sira(surum):
    eslesme = BICIM.fullmatch(surum)
    return tuple(int(eslesme[i]) for i in (1, 2, 3)) if eslesme else None


def sec(liste, simdiki):
    adaylar = [
        v["cef_version"]
        for v in liste["windows64"]["versions"]
        if v["channel"] == "stable" and sira(v["cef_version"])
    ]
    adaylar = [a for a in adaylar if sira(a)[0] % 4 == 0 and sira(a) > sira(simdiki)]
    return max(adaylar, key=sira, default=None)


def main():
    with open("CEF_VERSION", encoding="ascii") as dosya:
        simdiki = dosya.read().strip()
    if len(sys.argv) > 1:
        with open(sys.argv[1], encoding="utf-8") as dosya:
            liste = json.load(dosya)
    else:
        with urllib.request.urlopen(LISTE, timeout=60) as yanit:
            liste = json.load(yanit)
    yeni = sec(liste, simdiki)
    print(f"Şu anki: {simdiki}, yeni: {yeni or 'yok'}")
    if yeni:
        with open("CEF_VERSION", "w", encoding="ascii") as dosya:
            dosya.write(yeni + "\n")
    if "GITHUB_OUTPUT" in os.environ:
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="ascii") as cikti:
            cikti.write(f"yeni={'evet' if yeni else 'hayir'}\n")


if __name__ == "__main__":
    main()
