# How to continue the shorts and reels from another chat
Read STATUS.md first (finished / unfinished list), then GUIDE.md (storyboard format).
Nothing licensed is on this branch. You also need, from Drive or GitHub:
- recordings: run getaudio.py (GitHub artifacts `v4-audio-<key>`; needs *.blob.core.windows.net allowed) into a4/<key>/
- music `audiodollar.mp3` and sound effects: private pack in Drive folder SCAITECHS_Media_Library (keep out of this repository)
- photo scenes: r/fiber.jpg, cluster.jpg, factory.jpg, r/hdd/, r/net/ from the same Drive folder
Steps for one video NAME = KEY_reel or KEY_short:
1. align.py KEY (word timing, writes words/KEY.json)   2. kit.py check NAME
3. push kit/run.txt with NAME in kit/jobs.json: the workflow "Shorts drawing" draws all scenes without photos; fetch.sh RUN_ID brings the pieces back
4. assemble.py NAME: photo scenes, joining, sound, subtitles, automatic checks, 720p copy
5. AI peer review (Gemini, scaitechs@gmail.com), must be GREEN   6. website, then YouTube (Flavio's order of 22 Dec 09-43)
Page layout approved by Flavio: reel at the top of the article page, then the short, then the full video.
