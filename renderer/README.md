# Renderer

See the repository README for the workflow. Engine notes:
- Specs: sections > scenes (`chrome`: full | plain | dark, `layout`: title | endscreen for dark cards) > elements in world units > steps.
- Element types: box, card, row, text, arrow (dashed, color), window (mock-up frame), counter, spinner.
- Steps: fade, spotlight (group + ids, others to 0.48), undim, frame_off, camera (fit ids or "full", maxz, padx, clamp), counter.
- Step and scene anchors are narration phrases (optionally "phrase +1.5s"), converted to time by word position, so animation stays
  in sync when timings are re-measured from the real audio.
- A section with `"narration": ""` and `"hold": N` adds N seconds without captions (end-screen hold).
- Edge fade widens only while content extends beyond the view; static layouts near the panel edge are never dimmed.
