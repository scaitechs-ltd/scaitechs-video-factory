# Format contract

One file per format: `variety/formats/<format>.py`. It exposes:

    NAME = 'follow_token'; TITLE = 'Follow the Token'
    KINDS = {'kind': 'what it shows and its data fields, with types and maximum lengths'}
    TRAITS = dict(stage='continuous world|desk|split|board|timeline|editor|chart|map', camera='pan|zoom|fixed|orbit',
                  motion='path|morph|assembly|...', opening='...', transition='camera|morph|wipe|...')   # read by the sameness check
    def make(story, style, size): return Film(...)      # validate the data here and raise ValueError with a clear message
    Film.draw(g, t)                                     # draws the WHOLE frame at time t (any t, any order, no saved state)

Rules
- `draw` is a pure function of t. Randomness only through core.rnd.
- One persistent world per film: things move, change and stay. Never cut between unrelated slides. Never a lone box with a heading.
- Something meaningful moves or changes at least every 5 seconds of narration, but motion always explains (change, cause, order, focus). No decoration for its own sake.
- Hold the finished state of a step at least 1 second.
- Text on screen: labels, never sentences read aloud. 34 px or larger on a 1080 stage (44 px on vertical), 7 words or fewer. Nothing cut off or overlapping. Keep 60 px clear at the edges, and the bottom 90 px free for captions on 16:9.
- Colours only from `style` (the section colour must be the dominant one). All `core.GROUNDS` must work.
- No hexagon backdrops, no left accent stripes on cards, no small-caps kicker over every title, no neon glow.
- Must differ from every other format in layout, camera and transitions, not in colour only.
- Works at both sizes when `VERTICAL = True`; otherwise raise for 9:16.
- On-screen example data is invented; when shown, the words "Invented data" appear small on screen.
- House style: DB2, ORACLE, SQL SERVER in capitals; "Maximo Application Suite" in full; British English; no client, employer, colleague or real site names; never "Flavio" as a presenter.
