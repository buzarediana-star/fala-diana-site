#!/usr/bin/env python3
"""Met à jour data/videos.json à partir du flux RSS public de la chaîne YouTube Fala Diana.
Lancé automatiquement par GitHub Actions (.github/workflows/youtube.yml).
Langue de chaque vidéo : data/video_lang.json (réglage manuel) en priorité,
sinon d'après les hashtags du titre ou de la description :
  #aprenderfrances / #aprenderfrancês / #francês / #frances  -> page PT (Brésiliens)
  #apprendreleportugais / #portugaisdubresil / #portugais     -> page FR (francophones)
  aucun des deux                                               -> les deux pages
"""
import json, os, urllib.request, xml.etree.ElementTree as ET

CHANNEL_ID = "UCSk9FtcDrFMzYi-jD7diuIg"
FEED = f"https://www.youtube.com/feeds/videos.xml?channel_id={CHANNEL_ID}"
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "videos.json")
LANGS = os.path.join(ROOT, "data", "video_lang.json")
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015",
      "media": "http://search.yahoo.com/mrss/"}
PT_TAGS = ("#aprenderfrances", "#aprenderfrancês", "#francês", "#frances")
FR_TAGS = ("#apprendreleportugais", "#portugaisdubresil", "#portugaisdubrésil", "#portugais")

def guess(text):
    t = text.lower()
    pt = any(h in t for h in PT_TAGS); fr = any(h in t for h in FR_TAGS)
    return "pt" if pt and not fr else "fr" if fr and not pt else "both"

def main():
    req = urllib.request.Request(FEED, headers={"User-Agent": "Mozilla/5.0 (fala-diana-site)"})
    root = ET.fromstring(urllib.request.urlopen(req, timeout=30).read())
    manual = json.load(open(LANGS)) if os.path.exists(LANGS) else {}
    vids = []
    for e in root.findall("a:entry", NS):
        vid = e.findtext("yt:videoId", namespaces=NS)
        title = e.findtext("a:title", namespaces=NS) or ""
        desc = e.findtext("media:group/media:description", default="", namespaces=NS)
        thumb = os.path.join(ROOT, "assets", f"yt-{vid}.jpg")
        vids.append({"id": vid, "title": title, "published": e.findtext("a:published", namespaces=NS),
                     "lang": manual.get(vid) or guess(title + " " + desc),
                     "thumb": f"assets/yt-{vid}.jpg" if os.path.exists(thumb) else f"https://i.ytimg.com/vi/{vid}/hqdefault.jpg"})
    vids.sort(key=lambda v: v["published"], reverse=True)
    new = json.dumps(vids[:12], ensure_ascii=False, indent=1)
    old = open(OUT).read() if os.path.exists(OUT) else ""
    if new != old:
        open(OUT, "w").write(new); print(f"{len(vids)} vidéos, fichier mis à jour")
    else:
        print("rien de nouveau")

if __name__ == "__main__":
    main()
