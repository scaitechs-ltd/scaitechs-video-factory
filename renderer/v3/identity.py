"""Per-episode visual identity inside the area palette (Flavio, 21 Dec 2026 23:45 CET).

Every episode keeps its area's house colours and fonts, but gets its own:
  motif (background pattern), title sequence, chapter-card/wipe design, hero diagram style, progress-bar style,
  secondary accent (a tint of the area colour) and its own rotation order for the photo and kinetic layouts.
Episode n of a series takes combination n of a fixed walk through the options with co-prime strides, so episodes of
the same series never share the same (title sequence, chapter card, motif) triple until the options run out.
tools/gate_v3.py fails a build that is too close to another episode of the same series.
"""
import hashlib, random, re

MOTIFS = ["dots", "diagonals", "hexgrid", "waves", "circuit", "rings", "chevrons", "isogrid"]
TITLE_SEQ = ["punch", "slide", "typewriter", "split"]
CHAPTER_CARD = ["slab", "diagonal", "iris", "shutter"]
DIAGRAM = [{"shape": "round", "conn": "curved", "depth": "iso"}, {"shape": "pill", "conn": "straight", "depth": "flat"},
           {"shape": "chamfer", "conn": "elbow", "depth": "iso"}, {"shape": "square", "conn": "curved", "depth": "flat"},
           {"shape": "round", "conn": "elbow", "depth": "flat"}]
PROGRESS = ["segments", "ticks", "dots"]
ACCENT2 = {"maximo": ["#13A3E6", "#7FB3FF", "#2EC4B6", "#5B8FE0", "#9FD8FF"],
           "mri": ["#5FD89E", "#2DB87A", "#A8E6C5", "#1E8A57", "#7FD1AE"]}
PHOTO_LAYOUTS = ["photo_full", "photo_split", "photo_frame", "photo_band"]
KINETIC_LAYOUTS = ["kt_center", "kt_stack", "kt_plate", "kt_block"]


def episode_number(ep):
    m = re.search(r"(\d+)$", ep or "")
    return int(m.group(1)) if m else int(hashlib.md5((ep or "x").encode()).hexdigest()[:4], 16)


def identity(ep, theme="maximo", series=""):
    n = episode_number(ep)
    salt = int(hashlib.md5((series or "").encode()).hexdigest()[:4], 16) % 7
    rnd = random.Random(f"{series}:{ep}")
    photo = PHOTO_LAYOUTS[:]; kt = KINETIC_LAYOUTS[:]
    rnd.shuffle(photo); rnd.shuffle(kt)
    k = n + salt
    return {
        "episode": ep, "n": n,
        "motif": MOTIFS[(k * 3) % len(MOTIFS)],
        "title_seq": TITLE_SEQ[k % len(TITLE_SEQ)],
        "chapter_card": CHAPTER_CARD[(k * 3 + 1) % len(CHAPTER_CARD)],
        "diagram": DIAGRAM[(k * 2) % len(DIAGRAM)],
        "progress": PROGRESS[k % len(PROGRESS)],
        "accent2": ACCENT2.get(theme, ACCENT2["maximo"])[(k * 2 + 1) % 5],
        "photo_rotation": photo, "kinetic_rotation": kt,
        "seed": rnd.randint(1, 10 ** 6),
    }
