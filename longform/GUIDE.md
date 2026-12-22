# Storyboard guide: SCAITECHS long videos in the approved look
You write ONE file: ep/KEY/sb.json. The engine draws, times and checks it. Work in /home/claude/work/eng. Do not edit engine files (r/, *.py). Do not publish, push or upload anything.

## Your input
- ep/KEY/script.txt: exactly what is said, with seconds. The recording is final: never change words.
- REPO/episodes/KEY/v4/scenecues.md (REPO=/home/claude/work/v4/newfac): older scene ideas. Use its facts, code lines and numbers, not its layouts. Never invent facts, figures or commands beyond the script and this file.
- media.csv: licensed photos and clips. Search it with grep on query, tags or episode=KEY. Use the `file` value.
- r/icons.json: allowed icon names (python3 -c "import json;print(*sorted(json.load(open('r/icons.json'))))").

## What Flavio approved
Lively motion graphics: one idea per screen, few very large words, a picture that explains the word being spoken, a new element every 1 to 3 seconds (never more than 4.5 s without one), a new scene every 4 to 9 seconds, never the same layout twice in a row, backgrounds that change. No paragraphs. On-screen text is a short label, not the sentence being spoken. He rejected videos that were boring, static, or one box on a screen.

## File format
{"title": video title without episode number, "next": title of the next video from scenecues (next_title) , "chapters":[{"title":"short chapter name","scene":1},...] (scene = 1-based number of the chapter's first scene), "scenes":[...]}
Every scene: "type", "from" (3 to 7 consecutive words from script.txt where the scene starts, in order through the script; first scene needs none), optional "title" (max about 40 characters), "bg".
Every item can have "at": words spoken INSIDE that scene (between its "from" and the next scene's "from"). The item appears exactly then. Choose the word that names it. Quote words as in script.txt; long enough to be unique in the scene.
bg: dark, light, blue, sky, teal, yellow, coral, purple. Blue family is the Maximo colour; use the others as accents. Do not repeat the same bg twice in a row.
Optional on any scene: "illustrative":true (put it on EVERY scene with invented figures or a synthetic example), "code_tag":"setting: value" with "code_tag_at".

## Scene types
- opener: title, sub, kicker, icon, media, sub_at. First scene only. Keep it 4 to 7 s.
- chapter: title, n (chapter number), icon, bg. 1.8 to 3 s, start of each chapter; "from" = the first words of the chapter, and the next scene starts a few words later.
- lines: lines:[{text, at, accent}], icon, bg. 1 to 4 short big lines with one hero icon.
- columns: cols:[{title, sub, icon, color, at, sub_at, bad, bad_at, ok, ok_at}] 2 to 4 full-height colour columns. First col appears at once.
- flow: title, nodes:[{id,label,sub,icon,color,x,y,at,state:"ok|bad|wait",state_at}], links:[{from,to,at,state:"bad",state_at}]. A diagram that builds; the view travels along it. x = column 0,1,2..., y = row (-1, 0, 1). Default is one row. Best scene for systems, data and process.
- steps: title, climb:true for a ladder, items:[{label,icon,at,color}] 3 to 8.
- checks: title, items:[{label,icon,at,state:"bad"}]. Up to 4 = big rings; "rows":true or more than 4 = list with ticks (max 8).
- compare: left:{title,icon,color,items:[{text,at,state}]}, right:{..., "at": phrase}, vs:"vs". Max 3 items a side.
- metric: title, items:[{value,pre,unit,label,at,accent}] 1 to 3 big numbers that count up.
- bars: title, items:[{label,value,unit,color,at}], max. Only with real or illustrative numbers from the script.
- code: title, file, code:[{text,at,state:"bad|ok",dim}], note, note_at. Lines typed as spoken, max 9, max 60 characters each.
- question: text, kicker, text_at. For the challenger's questions.
- photo: media, lines:[{text,at,accent}] real photo or clip, slow move, 1 to 3 short lines. 3 to 6 s. One or two per chapter, only when it shows the real thing being discussed.
- pitfall: wrong, right, wrong_at, right_at. Red mistake, then green answer.
- matrix: title, cols:[...], rows:[{label,cells:["yes"|"no"|short text],at}] max 3 cols, 5 rows.
- cycle: title, center, center_icon, items (3 to 6) with at. A loop.
- layers: title, items:[{label,sub,icon,color,at}] a stack built from the bottom, 3 to 6.
- grid: title, items:[{label,sub,icon,color,at,state,state_at}] 2 to 8 coloured tiles.
- end: title, next. Last scene, no "from". The engine adds logo, contact, disclaimer and AI label.

## Quantity
About 95 to 130 scenes for 13 minutes. Use at least 12 different types. Any scene longer than 9 s needs items spread through it, or split it.

## Rules (the checker enforces most)
British English. "Maximo Application Suite" in full, never MAS. DB2, ORACLE, SQL SERVER in capitals. No episode numbers. No client, colleague or real site names. No presenter name except Ada, Mark or Mei. Vendor names only as text. Do not use "tick", "TODO" or production notes on screen.
If the script says something you believe is technically wrong, do not hide it: report it at the end.

## How to work
1. Read script.txt fully and scenecues.md. Write sb.json in one go with a Python script or the Write tool.
2. python3 build.py check KEY  -> fix every ERROR and most warnings. For part of the video: python3 build.py check KEY 1-30
3. LOOK at the sheets it lists (Read the jpg files): two frames per scene, numbered. Fix wrong pictures, thin or empty scenes, overlaps, weak icons, scenes that do not explain the word being spoken with the sound off.
4. Repeat until 0 errors and you would be proud to show it. Never run "render".
5. Report in under 150 words: scenes, errors left, photos used, any factual doubt (quote the sentence and its second), any engine fault with scene number.

## Learned from the pilot (ep/mas92_ep03/sb.json is a good example to read first)
- A photo must show the real thing (server room, cables, pump, engineer's hands, padlock for security). Look at the picture before using it (Read lib/FILE). No odd metaphors such as a carpenter's plane for prerequisites.
- Prefer flow, steps, code, matrix, bars, cycle and layers for the actual teaching; lines and columns are for short beats. Not more than 20 scenes of any one type.
- A row of two nodes is weak: give a flow 3 to 6 nodes.
- A "metric" with a small count ("4 changes") is weak: use grid or columns that name them.
- Work only in ep/YOUR_KEY. Other agents are working at the same time. The check command queues by itself; be patient.
