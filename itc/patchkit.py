"""Italian fixed texts, dates, numbers and labels in a copy of a drawing kit: python3 itc/patchkit.py KITDIR. Author: Flavio Negri."""
import sys,re,os
K=sys.argv[1]; FIX={'Full video on':'Articolo completo su','Choose this':'Meglio questa','Watch next':'Per approfondire','AI-generated voice':'Voce generata dall’IA','Illustrative example':'Esempio illustrativo',
'Examples are synthetic unless a source is named. General information only, not professional advice. Independent of the vendors named. SCAITECHS LTD accepts no responsibility for errors in, or reliance on, this content.':'Gli esempi sono inventati, salvo dove è citata una fonte. Informazioni generali, non una consulenza professionale. Contenuto indipendente dai produttori citati. SCAITECHS LTD declina ogni responsabilità per errori nei contenuti o per l’uso che ne viene fatto.'}
for n in('kit.js','base.js','people.js'):
    p=f'{K}/{n}'
    if not os.path.exists(p): continue
    s=open(p,encoding='utf8').read()
    for a,b in sorted(FIX.items(),key=lambda x:-len(x[0])): s=s.replace(a,b)
    s=s.replace("'en-GB'","'it-IT'").replace('at(540,1402,','at(540,1446,').replace(':1402,D.disc',':1446,D.disc').replace("cta||'Articolo completo su'} <span","cta||'Articolo completo su'} <span")
    if n=='kit.js':
        a="const n=parseFloat(m[2].replace(/,/g,'')),d=(m[2].split('.')[1]||'').length;v=m[1]+num(n*lerp(.2,1,io(cl((T-c.s+.2)/1.05))),d)+m[3]"
        assert a in s,'versus counter'
        s=s.replace(a,"const w=m[2],th=/^\\d{1,3}(\\.\\d{3})+$/.test(w),co=w.includes(','),n=th?+w.replace(/\\./g,''):co?+w.replace(/\\./g,'').replace(',','.'):+w,d=th?0:co?w.split(',')[1].length:(w.split('.')[1]||'').length,q=io(cl((T-c.s+.2)/1.05));let u=num(n*lerp(.2,1,q),d);if(!th&&!co)u=n<1000?u.replace(',','.'):u;v=c.still||q>=1||isNaN(n)?b.value:m[1]+u+m[3]")
        s=s.replace("{st:'font-size:58px;white-space:nowrap',o:P(s+1.2)}","{st:'font-size:52px;white-space:nowrap',o:P(s+1.2)}")
    if n=='kit.js':   # 1 Jan 2027: kits of other branches get the notes card too; the words come with the timed file (legal_source.py)
        if 'notesCard' not in s:
            a='end(c){'; assert s.count(a)==1,'end card'; s=s.replace(a,a+'if(isNotes(c))return notesCard(c);')
            s+='''
const isNotes=c=>c.type=='end'&&D.notes&&T>c.e-D.notes_s;
function notesCard(c){const t0=c.e-D.notes_s,o=P(t0,.3);return `<div class=a style="inset:0;background:linear-gradient(160deg,#0d1530,${B2})"></div>`+blocks('#fff',.05,40)+`<div class=a style="left:90px;top:330px;width:900px;opacity:${o}"><img src=logo.png style="width:440px;display:block;margin-bottom:56px">${[D.voice_note+'.',...D.notes].map(x=>`<div style="font-size:50px;font-weight:600;line-height:1.3;margin-bottom:30px">${x}</div>`).join('')}</div>`+svg(line(90,1560,lerp(90,990,cl((T-t0)/D.notes_s)),1560,Y,10))}
'''
        s=re.sub(r"(?<!\|\|)'Voce generata dall’IA'","(D.voice_note||'Voce generata dall’IA')",s).replace("'Voce generata dall’IA · '+","(D.voice_note||'Voce generata dall’IA')+' · '+")
    open(p,'w',encoding='utf8').write(s)
# long Italian words: the letters of one text become a little smaller (list "fit" of the storyboard, written by make.py), never the wording first
p=f'{K}/kit.js'; s=open(p,encoding='utf8').read(); a=' await Promise.all([...document.images].map(x=>x.decode().catch(()=>0)))};'; assert s.count(a)==1,'seek'
s=s.replace(a," fitAll();\n"+a)+"""
const FK=t=>t.trim().slice(0,50);
function fitAll(){const F=D.fit;if(!F)return;document.querySelectorAll('#a div,#a span,#b div,#b span').forEach(e=>{if(e.children.length&&![...e.childNodes].some(n=>n.nodeType==3&&n.textContent.trim()))return;const f=F[FK(e.textContent)];if(!f||e.dataset.f)return;[e,...e.querySelectorAll('*')].map(x=>[x,parseFloat(getComputedStyle(x).fontSize)]).forEach(([x,z])=>{x.style.fontSize=Math.max(30,z*f)+'px';x.dataset.f=1})})}
"""
open(p,'w',encoding='utf8').write(s)
# 28 Dec 2026: a version number keeps its point in the counter; the pill of a limit line can be moved; a comparison that both sides win is not dimmed
p=f'{K}/kit.js'; s=open(p,encoding='utf8').read()
for a,b in ((",f=x=>(c.prefix||'')+num(x,d)+",",f=x=>(c.prefix||'')+(c.point?x.toFixed(d):num(x,d))+"),("pop(Math.min(780,Math.max(300,110+lx*w+w/2)),y0-H*c.limit.value/mx-54","pop(c.limit.x||Math.min(780,Math.max(300,110+lx*w+w/2)),y0-H*c.limit.value/mx-54"),("lose=won&&w.side!=k;","lose=won&&(w.side=='a'||w.side=='b')&&w.side!=k;")):
    if a in s: s=s.replace(a,b)
    else: print('not in this kit:',a[:40])
open(p,'w',encoding='utf8').write(s)
# title in the file properties comes from the Italian storyboard
p=f'{K}/assemble.py'; s=open(p).read(); s,n=re.subn(r"title=\(?(?:d\['title'\] if [^\n]*?else )?T\[key\]\)?","title=d['title']",s); assert n==1,'assemble title'
s=re.sub(r"\nT=\{[^\n]*\n","\n",s); open(p,'w').write(s)
