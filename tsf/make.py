"""make.py ITEM VOICE_DIR CLIP_DIR OUT_DIR [--draft]: picture on the recorded voice, own music, captions, thumbnail, checks without outside AI. Publishes nothing."""
import datetime, difflib, json, os, re, subprocess, sys
import common as C
NOW = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')
GAP, TURN, LEAD, HOLD = .28, .42, .45, 5.0
run = lambda *a, **k: subprocess.run([str(x) for x in a], check=True, **k)
def dur(f): return float(subprocess.check_output(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', f]))
def name(item):
    n = name_en(item)
    return n if C.LANG != 'it' else n.replace('_v5.0', '_IT_v5.0') if n.endswith('_v5.0') else n.replace('_v4.0_Reel', '_IT_v4.0_Reel')
def name_en(item): k, p = item.split('-'); return f'TWG_{k}_v5.0' if p == 'long' else f"TWG_{k}{'' if p == 'short' else '_60s' if p == 'reel' else '_' + p + '_60s'}_v4.0_Reel_v3.0_916"   # as on the website: the reel is the 60s one
def phrases(say, a, b, top):
    """caption pieces of at most `top` characters, time shared by length"""
    out, cur = [], ''
    for w in say.split():
        if cur and (len(cur) + 1 + len(w) > top or (cur[-1] in '.?!' ) or (cur[-1] in ',;:' and len(cur) > top * .5)): out.append(cur); cur = w
        else: cur = (cur + ' ' + w).strip()
    out.append(cur); cost = [len(x) + 2 + 5 * (x[-1] in '.?!') for x in out]; T = a; r = []
    for x, c in zip(out, cost): e = T + (b - a) * c / sum(cost); r.append((round(T, 2), round(e, 2), x)); T = e
    return r
def main(item, vd, cd, out, draft):
    f = C.load(item); part = item.split('-')[1]; long = part == 'long'; os.makedirs(out, exist_ok=True); N = name(item); L = f['lines']
    clips = json.load(open(cd + '/clips.json')) if os.path.exists(cd + '/clips.json') else {}
    t = LEAD; B = []; caps = []; subs = []; times = []; wav = []
    for i, l in enumerate(L):
        m = f'{vd}/{C.key(l)}.mp3'; d = dur(m) if os.path.exists(m) else len(l['say']) / 15.5; wav.append((m, t, d)); s = l.get('show')
        if s:
            s = dict(s); s['at'] = round(max(0, t - .18) if B else 0, 2)
            if s['kind'] == 'scene':
                c = clips.get(str(i))
                if c: s['clip'] = c['file']
                else: s = dict(kind='title', head=s['head'], sub='', at=s['at'])
            elif s['kind'] == 'figure': s['file'] = os.path.join(C.ROOT, s['file'])
            elif f['style'] == 'map': s.setdefault('places', [['London' if C.LANG != 'it' else 'Londra', -.1276, 51.5072], ['Edinburgh' if C.LANG != 'it' else 'Edimburgo', -3.1883, 55.9533], ['Bristol', -2.5879, 51.4545]]); s.setdefault('routes', [[0, 1], [1, 2], [2, 0]])
            if B and s['at'] - B[-1]['at'] < .4: s['at'] = round(B[-1]['at'] + .4, 2)
            B.append(s)
        times.append(t); subs += phrases(l['say'], t, t + d, 80); caps += [] if long else phrases(l['say'], t, t + d, 27); t += d + (TURN if i + 1 < len(L) and L[i + 1]['who'] != l['who'] else GAP)
    for b in B:
        for q in ('head', 'sub', 'text'):
            if isinstance(b.get(q), str): b[q] = re.sub(r'"([^"]*)"', '\u201c\\1\u201d', b[q])
        if b.get('items'): b['items'] = [re.sub(r'"([^"]*)"', '\u201c\\1\u201d', x) for x in b['items']]
    if f['style'] == 'big_words':                                           # poster lines hold 14 characters
        import textwrap
        for b in B:
            if b['kind'] == 'title' and '\n' in b.get('head', '') and max(map(len, b['head'].split('\n'))) > 14:
                for w in range(8, 15):
                    q = textwrap.wrap(b['head'].replace('\n', ' '), w, break_long_words=False)
                    if len(q) <= 5 and max(map(len, q)) <= 14: b['head'] = '\n'.join(q); break
            if b['kind'] == 'number': b['text'] = b['text'].replace(' (invented example)', '').replace(' (esempio inventato)', '')
    lib = json.load(open(C.H + '/library.json')); calm = lambda c: lib.get((re.findall(r'\d{2,}', os.path.basename(c['file'])) or ['0'])[0], {}).get('mood') not in ('success', 'problem')
    pool = [c['file'] for c in clips.values() if calm(c)] or [c['file'] for c in clips.values()]; nt = nn = 0                 # titles and numbers move too: beside a clip, over a tinted clip, or drawn
    for b in B:
        if not pool or b['kind'] not in ('title', 'number'): continue
        if b['kind'] == 'title': nt += 1; mode = ('', 'split', 'tint')[nt % 3]
        else: nn += 1; mode = ('', 'tint')[nn % 2]
        j = B.index(b); hold = (B[j + 1]['at'] if j + 1 < len(B) else t) - b['at']
        if not mode and hold > 6.5: mode = 'tint'
        if not mode and f['style'] == 'big_words' and (hold > 4.6 or 'scaitechs' in str(b.get('head')).lower()): mode = 'tint'      # a still poster never stands long
        if mode:
            i = B.index(b); need = (B[i + 1]['at'] if i + 1 < len(B) else t) - b['at'] + .6; near = {x.get('clip') for x in B[max(0, i - 2):i + 3]}; q = [c for c in pool if c not in near] or pool; c = q[(nt * 5 + nn * 3) % len(q)]
            b.update(mode=mode, clip=c, off=round(max(0, min(2 + (nt + nn) % 5, dur(c) - need)), 2))
    end = t; hold = HOLD if long else 3.2; B.append(dict(kind='end', at=round(end, 2), version='5.0' if long else '4.0', date='December 2026' if C.LANG != 'it' else 'Gennaio 2027')); total = round(end + hold, 2)
    st = dict(lang=C.LANG, id=item, title=f['title'], theme='maximo', ground='paper', format='v4_fig', style='v4_' + f['style'], size='16:9' if long else '9:16', beats=B, ai_voice=True, captions=[(a, b, C.re.sub(r'(?i)scaitechs (?:dot|punto) com', 'www.scaitechs.com', x)) for a, b, x in caps], total=total)
    p = f'{out}/{N}.story.json'; json.dump(st, open(p, 'w'), indent=1); base = f'{out}/{N}'
    if draft:
        a = [str(round((x['at'] + y) / 2 + .2, 2)) for x, y in zip(B, [q['at'] for q in B[1:]] + [total])]; return run(sys.executable, '-m', 'variety.render', p, '--stills', ','.join(a), '--out', base, cwd=C.ROOT)
    run(sys.executable, '-m', 'variety.render', p, '--out', out + '/pic.mp4', cwd=C.ROOT)
    from variety import legal_source; total = round(total + legal_source.NL, 2)          # variety.render adds the notes card after the last picture
    # sound: every line at its place, our own music far below
    from variety import music
    M = [k for k in music.PIECES if k.startswith(f['style'])] or sorted(music.PIECES); music.track(M[sum(map(ord, item)) % len(M)], total, out + '/m.wav', lufs=-37)
    cmd = ['ffmpeg', '-v', 'error', '-y', '-i', out + '/pic.mp4', '-i', out + '/m.wav']; g = ''
    for i, (m, a, _) in enumerate(wav): cmd += ['-i', m]; g += f'[{i + 2}:a]aresample=48000,adelay={int(a * 1000)}:all=1[v{i}];'
    g += ''.join(f'[v{i}]' for i in range(len(wav))) + f'amix=inputs={len(wav)}:normalize=0:duration=longest,loudnorm=I=-15:TP=-2:LRA=9,aresample=48000,apad[v];[v][1:a]amix=inputs=2:normalize=0:duration=shortest,alimiter=limit=0.84,aformat=channel_layouts=stereo[a]'
    film = base + '.mp4'; run(*cmd, '-filter_complex', g, '-map', '0:v', '-map', '[a]', '-c:v', 'copy', '-c:a', 'aac', '-b:a', '192k', '-t', total, '-movflags', '+faststart', '-metadata', 'title=' + f['title'], '-metadata', 'artist=SCAITECHS LTD', '-metadata', 'copyright=SCAITECHS LTD', film)
    os.remove(out + '/pic.mp4'); os.remove(out + '/m.wav')
    ts = lambda x: f'{int(x // 3600):02d}:{int(x // 60) % 60:02d}:{int(x % 60):02d},{int(round(x % 1 * 1000)) % 1000:03d}'
    def two(x):
        if len(x) <= 42: return x
        w = x.split(); j = min(range(1, len(w)), key=lambda j: abs(len(' '.join(w[:j])) - len(' '.join(w[j:])))); return ' '.join(w[:j]) + '\n' + ' '.join(w[j:])
    open(base + '.srt', 'w').write('\n'.join(f"{i + 1}\n{ts(a)} --> {ts(b)}\n{two(re.sub(r'(?i)scaitechs (?:dot|punto) com', 'www.scaitechs.com', x))}\n" for i, (a, b, x) in enumerate(subs)))
    run('ffmpeg', '-v', 'error', '-y', '-ss', max(.5, (B[1]['at'] if len(B) > 1 else 2) - .4), '-i', film, '-frames:v', 1, '-q:v', 3, base + '.jpg')
    run('ffmpeg', '-v', 'error', '-y', '-i', film, '-vf', f"fps=1/{5 if long else 2.5},scale={480 if long else 216}:-2,tile={'7x5' if long else '12x3'}", '-q:v', 4, out + '/look_%02d.jpg')
    # checks without outside AI
    log = subprocess.run(['ffmpeg', '-hide_banner', '-i', film, '-vf', 'scale=480:-2,blackdetect=d=0.1:pix_th=0.04:pic_th=0.99,freezedetect=n=0.0006:d=1.5', '-af', 'ebur128=peak=true,silencedetect=n=-50dB:d=1.5', '-f', 'null', '-'], capture_output=True, text=True).stderr; s_ = log.split('Summary:')[1]; d = dur(film)
    q = dict(duration=round(d, 2), expected=total, loudness=float(re.search(r'I:\s+(-?[\d.]+)', s_)[1]), peak=float(re.search(r'Peak:\s+(-?[\d.]+)', s_)[1]), black=re.findall(r'black_start:([\d.]+)', log), frozen=[(a, b) for a, b in zip(re.findall(r'freeze_start: ([\d.]+)', log), re.findall(r'freeze_duration: ([\d.]+)', log)) if float(a) < end - 1], silence=[x for x in re.findall(r'silence_start: ([\d.]+)', log) if float(x) < end - 1], longest_picture=round(max(b['at'] - a['at'] for a, b in zip(B, B[1:])), 1), clips=len(clips), forbidden=[])
    q['why'] = [k for k, v in dict(length=abs(d - total) > .8, loudness=not -16.5 <= q['loudness'] <= -12.5, peak=q['peak'] > -.7, black=q['black'], frozen=[x for x in q['frozen'] if float(x[1]) > (9 if long else 5)], silence=q['silence']).items() if v]; q['pass'] = not q['why']
    from faster_whisper import WhisperModel
    import numpy as np; au = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', film, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).copy()
    seg, _ = WhisperModel('small.en' if C.LANG != 'it' else 'large-v3-turbo', device='cpu', compute_type='int8').transcribe(au, language=C.LANG, beam_size=1, condition_on_previous_text=False); heard = ' '.join(x.text for x in seg)
    if C.LANG == 'it': import numbers_it; lc = numbers_it.compare(L, heard)
    nz = lambda x: re.sub(r'[^a-z0-9 ]+', ' ', x.lower().replace("'", '')).split(); a = nz(' '.join(l['say'] for l in L)); b = nz(heard); sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    from numbers_alike import num; na, nb = num(' '.join(l['say'] for l in L)), num(heard); a, b = na, nb; sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
    if C.LANG != 'it':
        hit = sum(x.size for x in sm.get_matching_blocks()) / len(a); gaps = [(' '.join(a[i:j]), ' '.join(b[x:y])) for t_, i, j, x, y in sm.get_opcodes() if t_ != 'equal' and j - i >= 7]
        lc = dict(match=round(hit, 3), gaps=gaps, red_flags=[], diff=[(' '.join(a[i:j]), ' '.join(b[x:y])) for t_, i, j, x, y in sm.get_opcodes() if t_ != 'equal'][:60]); lc['pass'] = hit >= .86 and not gaps
    K = item.split('-')[0]; meta = json.load(open(C.H + '/meta.json')).get(K, {}) if os.path.exists(C.H + '/meta.json') else {}
    json.dump(dict(title=f['title'], description=f.get('caption') or meta.get('description', ''), tags=meta.get('tags', []), playlist='CAFM / EAM Academy', area=meta.get('area', 'Testing and Quality'), chapters=[dict(title=re.sub(r'\s+', ' ', b['head'].replace('*', '')).strip(' .'), at=b['at']) for b in B if b.get('head')] if long else []), open(out + '/meta.json', 'w'), indent=1)
    json.dump(dict(key='twg_' + item.lower().replace('-', '_'), item=item, name=N, title=f['title'], chapters=[], when=NOW, automatic=q, listening=lc, film=dict(verdict='NOT_REVIEWED'), clips=clips, verdict='HOLD'), open(out + '/result.json', 'w'), indent=1); print(N, 'automatic', q['pass'], q['why'], 'listening', lc['pass'], lc['match'], 'length', d, 'longest picture', q['longest_picture'])
if __name__ == '__main__': main(*sys.argv[1:5], '--draft' in sys.argv)
