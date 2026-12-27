import random
HER=["Indian","Italian","Black British","Spanish","Chinese","Brazilian","French","Nigerian","Korean","Colombian","Moroccan","British","Japanese","Greek","Ethiopian","Mexican","Pakistani","Polish","Filipino","Lebanese","Swedish","Vietnamese","Ghanaian","Turkish","Bolivian","Persian","Irish","Thai","Portuguese","mixed African and European"]
FACE=["oval face","heart-shaped face","slightly square jaw","soft round face","long elegant face","high cheekbones"]
EYES=["almond-shaped eyes","large expressive eyes","slightly hooded eyes","wide-set eyes","deep-set eyes"]
NOSE=["straight nose","gently rounded nose","slim nose","softly curved nose"]
HM=["short neat hair with a side part","short textured hair","medium hair brushed back softly","closely cut hair","short wavy hair"]
HF=["shoulder-length wavy hair","sleek chin-length bob","long straight hair","hair in a low bun","long softly curled hair","natural hair neatly styled"]
SM=["navy tailored suit and white open-collar shirt","charcoal suit, light blue shirt and tie","mid-blue suit and white shirt","dark grey suit with a fine-knit jumper"]
SF=["navy tailored blazer and ivory blouse","burgundy suit and cream top","charcoal suit and white blouse","forest green blazer and white top"]
SMILE=["relaxed bright smile","gentle confident smile","warm open smile"]
def face(i):
    r=random.Random(9000+i); w=i%2==1; h=HER[(i//2)%len(HER)] if i<60 else r.choice(HER); a=r.randint(30,35)
    p=(f"Studio headshot photograph of a very attractive {a} year old {h} {'woman' if w else 'man'}, professional IT consultant, {r.choice(FACE)}, {r.choice(EYES)}, {r.choice(NOSE)}, "
       f"{r.choice(HF if w else HM)}, smooth healthy skin with natural texture, {'light natural make-up' if w else 'clean-shaven'}, {r.choice(SMILE)}, {r.choice(SF if w else SM)}. "
       "Soft flattering window light, plain light grey background, 85mm lens, sharp focus on the eyes, elegant corporate portrait.")
    return dict(id=f"{i+1:03d}",seed=100000+i*37,age=a,look=h,sex='F' if w else 'M',prompt=p)
