"""Download tonight's narration artifacts (read only) and unpack them under a4/<key>/. Keeps the zips."""
import concurrent.futures as cf, os, subprocess, zipfile

W = "/home/claude/w"
R = "repos/scaitechs-ltd/scaitechs-video-factory/actions/artifacts"
os.makedirs(f"{W}/a4zip", exist_ok=True)
rows = [l.split("\t") for l in open(f"{W}/m/arts.tsv")]
rows = [(r[0], r[1][len("v4-audio-"):]) for r in rows if r[1].startswith("v4-audio-")]


def one(r):
    i, k = r
    z = f"{W}/a4zip/{k}.zip"
    for _ in range(3):
        d = subprocess.run(["gh", "api", f"{R}/{i}/zip"], capture_output=True).stdout
        if d[:2] == b"PK":
            open(z, "wb").write(d)
            out = f"{W}/a4/{k}"
            os.makedirs(out, exist_ok=True)
            with zipfile.ZipFile(z) as f:
                for n in f.namelist():
                    if n.endswith("/") or ".." in n or n.startswith("/"):
                        continue
                    open(os.path.join(out, os.path.basename(n)), "wb").write(f.read(n))
            return k, len(os.listdir(out))
    return k, 0


with cf.ThreadPoolExecutor(6) as ex:
    res = list(ex.map(one, rows))
print(len(res), "topics; failed:", [k for k, n in res if n == 0])
