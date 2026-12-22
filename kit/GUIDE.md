# Storyboard guide: SCAITECHS reels and shorts

You write two JSON storyboards per topic: `boards/KEY_reel.json` (40 to 60 s) and `boards/KEY_short.json` (120 to 180 s).
A vertical motion-graphics engine (kit.js) draws them; the voice is ALREADY recorded, so you may only use sentences that exist in `script/KEY.txt`, by id.
Work in /home/claude/w/kit. Study first: `boards/evo_ep02_reel.json`, `boards/evo_ep02_short.json` and their pictures in `stills/` (Read the .jpg). They pass every check and set the quality level.

Only create or edit your own boards. Do not edit kit.js, kit.py, base.js or other people's boards. Do not commit, upload, publish or contact anybody. If the engine itself seems broken, say so in your final report.

## Tools
- `python3 kit.py check KEY_reel KEY_short` : prints PASS or the list of problems. Must be PASS.
- `python3 kit.py stills KEY_reel` : contact sheet `stills/KEY_reel.jpg`. ALWAYS look at it with Read, fix what looks weak, run again. Add times to see exact moments: `stills NAME 3.2,7.5`.
(Ignore lines about accounts.google.com.)

## The story
- ONE message per video. The reel is one surprising problem and its fix. The short has 3 to 6 numbered parts ("part":1..n) that keep one promise made in the title scene ("5 rules", "3 checks").
- The reel and the short must open differently and must not be the same scenes twice.
- Hook: scene 1 shows the problem or the surprising number in the first second (reel under 5 s, short under 6.5 s). Never greet or introduce the presenter. Pick a hook sentence that makes sense cold, to a stranger.
- It must make sense with the sound OFF: heads + picture tell the story. And with the picture off: the chosen sentences, read one after the other, must flow as one logical text. Do not use a sentence starting with "It", "That", "So" if what it refers to was left out. Read your chain of sentences aloud in your head before building.
- Finish with the takeaway, then the disclaimer sentences in `validate`, then `end`.
- Pictures must SHOW the thing (a tank filling, a link breaking, a record moving), not only list words. Choose the scene type that matches the meaning. Vary them.

## Facts
- Every number, name and claim on screen must be in `script/KEY.txt` or in `../f/episodes/KEY/v4/article.md`. Never invent a figure, a percentage or a result. Do not turn "may" into "will".
- Read the section on your topic in `../f/docs/rewrite_v4/<series>/INDEPENDENT_REVIEW.md` and `../f/docs/rewrite_v4/flavio_fixes.md`: avoid any sentence flagged there as wrong or doubtful.
- Never use lines marked [challenger]. No client, colleague or real site names, no legal case names, no contract details.
- Product names in full: "Maximo Application Suite", never MAS. DB2, ORACLE, SQL SERVER in capitals. British English. No long dashes. No emoji. No episode numbers. Plain words. Correct spelling: check every on-screen word.
- "next" on the end card = the topic's title in `TITLES.tsv` (third column), exactly.

## Board
{"title":"short working title","theme":"<from TITLES.tsv>","next":"<title>","scenes":[...]}

### Every scene
- "type", "bg" (deep, light, navy, yellow, teal, purple, coral, alarm, split; two neighbours never the same; avoid coral/alarm except for problems), "part" (short only; not on hook, title, takeaway, validate, end).
- "say": list of ids in the order spoken: "p1s5" or {"id":"p1s5","from":"exact words","to":"exact words","gap":0.38}. from/to cut inside the sentence and are allowed ONLY at a comma, colon or full stop, and only when the meaning stays true and the sentence still sounds finished.
- "heads": [{"at":cue,"l1":"...","l2":"...","l2_at":cue,"tone":"bad|good"}] big two-line headline. Max 24 characters per line, best under 18. Needed on every type except versus, stamp, big, title, validate, end. Two to four heads per scene keep it moving. l1 + l2 must read as one sentence.
- "dur": seconds, only for scenes without speech (title 2.5, end 5). "hold": extra silence at the end (default 0.38).
- Exactly one scene in a reel (one or two in a short) is over a picture: "media": disk | fibre | cluster | factory | network (types big or counter).

### Cues (every "at")
- "word" = first time that word is spoken in this scene; "word#2" second time; "word+0.4" shifted; or a number = seconds from scene start. Numbers in the script are written as words ("two hundred"). Cue things exactly when the voice says them.
- Something must change at least every 2.7 s in a reel and 3.6 s in a short: add heads, pills, rows, events. The checker tells you where it is slow.

### Tones and icons
tones: good (teal), bad (coral), warn (yellow), main (theme colour), deep, dark, white, dim, db (DB2 green).
icons, only these: `python3 -c "import json;print(' '.join(json.load(open('r/icons.json'))))"`

### Scene types (fields)
- versus (hook): a:{label,value,icon,tone}, b:{label,value,tone}, ask, ask_at. value short: "£0", "40", "6 hours", "Pass". Numbers count up; "count":false stops that. ask max about 16 characters.
- stamp (hook): label, to, from?, suffix?, prefix?, unit?, clock?(seconds shown m:ss), pct(0-100 ring), bad(true/false), text (stamp). Ring runs 1.2 s, then stamps.
- big: lines:[{text,size:"s|m|l|xl",tone,at,mark?:cue (underline)}], media?. 2 to 4 lines, total height limited: at most one xl plus two m. 
- title (short, scene 2, no speech, dur 2.5): n:"5", words:"rules that last", band:{big?,text}, icons:[3-5].
- diagram: nodes:[{id,label,icon,sub?,type?:"tile|db|round",x:0..2,y:0..3,w?,h?,tone?,at}], links:[{a,b,id?,at?}], events:[{node,state:"good|bad|wait|dead|dim|normal",label?,x?,y?,at} or {link:"a-b",state:"good|bad|off",at}], pills?, stamp?. Tiles are 260 wide, columns 290 apart, rows 235 apart; w:420 for a wide one alone in its row. Keep a stamp off the nodes (stamp sits at y 1400, so use rows 0 to 2.4).
- tank: label, icon, levels:[{at,level:0..1,tone}], line:{level,text,at}, pills?.
- bars (horizontal): rows:[{label,value,text?,tone,at}], max?, pills?, stamp?. Real proportions.
- columns (vertical): cols:[{label,value,text?,tone,at}], limit:{value,text,at}?, max?.
- checklist: rows:[{text,sub?,icon,tone:"good|bad",at}] 3 to 5 rows; each ticks at its cue.
- grid: cells:[{text,sub?,icon,tone,at}] 4 to 8 cells, cols? (default 2), late:true to reveal cells only at their cue, stamp?.
- code: title, lines:[...] max 9 lines of 34 characters, at, cps (typing speed), hi:[{text,tone}] coloured words, verdicts:[{text,tone,icon,at}], stack?. Code must be correct and match the script or article.
- buckets: a:{title,at,tone}, b:{title,at,tone}, items:[{text,icon,to:"a|b",at}] 3 to 6, fly into their side.
- lanes: rows:[{label,chip,icon,tone,at}] 3 or 4, who does what.
- counter: from,to,at,at2 (count finishes),prefix,suffix,dec,label,tone,pct?,pills,media?.
- toggles: rows:[{text,icon,at,off?}] 3 or 4 switches.
- steps: rows:[{text,sub?,icon,at,tone?}] 3 to 6, a line runs down through them.
- table: head:[..], rows:[[..],..], widths:[fractions, sum 1], marks:[{r,c?,tone,text?,at}] highlight a row or cell. 2 or 3 columns, up to 5 rows. Rows appear at once, marks give the movement.
- layers: rows (bottom first):[{text,icon,at,tone?}] 3 to 5, a stack built by falling blocks.
- phone: title, items:[{text,icon,tone,at}] 3 or 4, stamp?.
- compare: a:{title,icon,tone,points:[{text,tone:"good|bad",at}]}, b:{...}, winner:{side:"a|b|both",text,at}. Points max about 22 characters.
- quote: text (what somebody says, max 90 characters), icon, at, cps, fields:[{label,value,tone,at}] up to 4, stamp?.
- tree: rows:[{text,d:0..3,icon,at,tone?}] up to 6.
- pages: n, at, tone, stamp:{text,tone,icon,at}, pills. A fan of documents.
- validate (second to last): say the independence and disclaimer sentences from the script; rows: exactly 3 {text,icon,at}, max about 28 characters each. "Independent of IBM" only if the script says so; use what the spoken sentence says.
- end: {"type":"end","dur":5}
- pills:[{text,tone,icon,at,until?}] small label below; stamp:{text,tone,icon,at}.

## Before you finish, for each board
1. check says PASS. 2. You looked at the stills after the last change: no text crowded, broken in an ugly place, covered or tiny; no scene half empty when it ends; the hook is clear in the first picture. 3. Every on-screen fact found in the script or article. 4. The spoken chain reads as one text. 5. Tone colours match the meaning (good is teal, bad is coral).
Final report: one line per board (PASS, length, the one message), plus any doubt about a fact or sound. Nothing else.

## Real timing (22 Dec, morning)
The recordings are here. `check` uses the real word times once `words/KEY.json` exists (files arrive through the morning) and estimates until then. If your topic has no words file yet, start writing; run `check` again at the very end when the file is there, and fix what moved. The real voice is a little slower than the estimates: aim for 46 to 56 s and 135 to 170 s.
Be economical: the machine is shared by many writers. Write a whole board in one go, then check. Look at the stills once or twice per board, not after every small edit.
