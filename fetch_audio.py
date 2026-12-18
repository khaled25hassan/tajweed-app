"""Downloads ayah clips for the examples in www/data.js (Husary Mu'allim + Minshawi).
Run:  python fetch_audio.py      (needs internet; skips files already downloaded)
Edit REC below if a folder name changes. Check the source's terms before public distribution."""
import re, os, urllib.request
BASE = "https://everyayah.com/data/{f}/{s:03d}{a:03d}.mp3"
REC = {"husary": ["Husary_Muallim_128kbps", "Husary_128kbps"],
       "minshawi": ["Minshawy_Murattal_128kbps", "Minshawy_Teacher_128kbps"]}
src = open("www/data.js", encoding="utf8").read()
items = sorted(set(re.findall(r"'(\w+)','(\d+):(\d+)'", src)))
ok = bad = 0
for rec, folders in REC.items():
    os.makedirs(f"www/audio/{rec}", exist_ok=True)
    for i, s, a in items:
        dest = f"www/audio/{rec}/{i}.mp3"
        if os.path.exists(dest): ok += 1; continue
        for f in folders:
            try:
                data = urllib.request.urlopen(urllib.request.Request(BASE.format(f=f, s=int(s), a=int(a)), headers={"User-Agent": "Mozilla/5.0"}), timeout=30).read()
                if len(data) > 2000:
                    open(dest, "wb").write(data); ok += 1; break
            except Exception:
                pass
        else:
            bad += 1; print("FAILED", rec, i, s + ":" + a)
print(f"done: {ok} ok, {bad} failed")
