"""stock.py NAME... : fetches the chosen free photos and clips (Pixabay) for this job only and writes the credits. Pictures are never stored in the repository."""
import json, os, sys, time, glob, subprocess, urllib.request, urllib.parse
H = os.path.dirname(os.path.abspath(__file__)); KEY = os.environ["PIXABAY_API_KEY"]; UA = {"User-Agent": "scaitechs-video-factory stock/1.0"}
C = json.load(open(sys.argv[1])); os.makedirs(f"{H}/r/stock", exist_ok=True)
def get(u, js=False):
    for a in range(6):
        try:
            d = urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=120).read(); return json.loads(d) if js else d
        except Exception as e: err = str(e).replace(KEY, "***"); time.sleep(5 * (a + 1))
    raise SystemExit("cannot fetch: " + err)
for n in sys.argv[2:]:
    p = f"{H}/boards/{n}.json"; b = json.load(open(p)); k0 = n.rsplit("_", 1)[0]; cr = []
    for i, m in b.get("stock", {}).items():
        c = C[m.get("from", k0)][str(m["line"])][int(m["pick"]) - 1]; vid = c["kind"] == "video"; fx = float(m.get("fx", 50)) / 100
        h = get("https://pixabay.com/api/" + ("videos/" if vid else "") + "?" + urllib.parse.urlencode(dict(key=KEY, id=c["id"])), True)["hits"][0]
        if vid:
            v = [x for x in h["videos"].values() if x.get("url") and x.get("height")]; ok = [x for x in v if 1000 <= min(x["height"], x["width"]) <= 2200] or v; u = max(ok, key=lambda x: x["height"])["url"]
        else: u = h.get("fullHDURL") or h["largeImageURL"]
        f = f"/tmp/{i}." + ("mp4" if vid else "jpg"); open(f, "wb").write(get(u))
        z = f"scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920:(iw-1080)*{fx}:(ih-1920)/2,unsharp=5:5:0.5"
        if vid:
            d = f"{H}/r/stock/{i}"; os.makedirs(d, exist_ok=True)
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", "fps=30," + z, "-frames:v", "240", "-q:v", "3", d + "/%03d.jpg"], check=True)
            m["n"] = len(glob.glob(d + "/*.jpg")); assert m["n"] > 30, i
        else: subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f, "-vf", z, "-frames:v", "1", "-q:v", "2", f"{H}/r/stock/{i}.jpg"], check=True)
        m["fx"] = 50; os.remove(f); cr.append(dict(scene=i, source="Pixabay", licence="Pixabay Content License", id=c["id"], page=c["page"], author=c["user"], kind=c["kind"])); print(i, c["kind"], m.get("n", 1), flush=True)
    json.dump(b, open(p, "w")); json.dump(cr, open(f"/tmp/out/{n}.credits.json", "w"), indent=1)
