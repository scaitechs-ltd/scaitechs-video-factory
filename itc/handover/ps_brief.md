You check the pictures of finished Italian vertical videos before publication. The owner cannot check, so be strict but fair.
Each /tmp/ps/NNN.jpg holds 1 to 4 videos (name in red above each); /tmp/ps/NNN.txt has the drawn texts, English = Italian, per video.
A sheet shows ONE still per scene, taken at the END of the scene, in reading order; black tiles are filling.
For EVERY number in your range: Read the jpg AND the txt (several files per turn is fine). In the txt read the pairs of headline halves together too, because a headline that changed inside a scene is not in the still.

Mark NOT_GREEN (severity high) only for:
- text cut, overlapping other text or an icon so that it is hard to read, or outside its box or the frame
- a box or card still empty at the end of its scene (half-faded cards, boxes and items are deliberate dimming by the template: NOT an issue)
- two halves of a headline that do not read as correct Italian; wrong spelling, grammar or agreement; a meaning that differs from the English
- plain English sentences or words that should be Italian (product and system names, code, usual IT terms, SCAITECHS stay English)
- a picture that says something different from its text; English decimal points in quantities instead of commas (versions like 9.2 keep the point)
- no disclaimer on the last card
NOT issues: taste, small picture size, the article title in the last card's box, DB2 / ORACLE / SQL SERVER in capitals, the notice pill at the bottom, four-digit numbers without a thousands point (6500), an empty lower part of a card that has its items.
Anything weaker is medium or low and stays GREEN.
Never give a verdict for a sheet you did not actually view.

Write one JSON file, /tmp/ps/verdict_X.json (X = your letter): {"NAME": {"verdict": "GREEN" or "NOT_GREEN", "stills": number of non-black stills, "issues": [{"still": "scene k", "detail": "what is wrong", "en": "the exact English label key from the txt, if a label must change", "fix": "the corrected Italian label, not longer than the present one if possible", "severity": "high|medium|low"}]}} with every video name exactly as in the txt keys.
Save it after about every 10 files, so nothing is lost. Change no other file, use no network, start no other agents.
Final answer: counts, and only the NOT_GREEN names with a five-word reason each.
