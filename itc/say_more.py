
# --- more names for the Italian clips: said the English way inside an Italian sentence (itc/say_more.py) ---
_M={'JavaScript':('ˈdʒɑːvəskrɪpt','JavaScript','Giàva script'),'Java':('ˈdʒɑːvə','Java','Giàva'),'Python':('ˈpaɪθən','Python','Pàiton'),'Excel':('ɪkˈsɛl','Excel','Ecsèl'),'Kubernetes':('ˌkuːbəˈnɛtiːz','Kubernetes','Cubernètis'),'Snowflake':('ˈsnəʊfleɪk','Snowflake','Snòufleic'),
'Copilot':('ˈkəʊpaɪlət','Copilot','Còupailot'),'Power Query':('ˈpaʊə ˈkwɪəri','Power Query','Pàuer Quìri'),'JSON':('ˈdʒeɪsən','Jason','gèison'),'XML':('ɛks ɛm ɛl','X M L','ecs em èl'),'ETL':('iː tiː ɛl','E T L','i ti èl'),'AWS':('eɪ ˈdʌbljuː ɛs','A W S','ei dàbliu ès'),'SSRS':('ɛs ɛs ɑː ɛs','S S R S','es es ar ès'),
'IWMS':('aɪ ˈdʌbljuː ɛm ɛs','I W M S','ai dàbliu em ès'),'PPM':('piː piː ɛm','P P M','pi pi èm'),'MCP':('ɛm siː piː','M C P','em si pì'),'MxLoader':('ɛm ɛks ˈləʊdə','M X Loader','em ecs Lòuder'),'OSLC':('əʊ ɛs ɛl siː','O S L C','ou es el sì'),'SLA':('ɛs ɛl eɪ','S L A','es el èi'),'KPI':('keɪ piː aɪ','K P I','chei pi ài'),
'CSV':('siː ɛs viː','C S V','si es vì'),'PowerShell':('ˈpaʊəʃɛl','PowerShell','Pàuer Scèl'),'GitHub':('ˈɡɪthʌb','GitHub','Ghìt-ab'),'Jira':('ˈdʒɪərə','Jira','Gìra'),'DevOps':('ˈdɛvɒps','DevOps','Dèvops'),'Foundry':('ˈfaʊndri','Foundry','Fàundri'),'WebSphere':('ˈwɛbsfɪə','WebSphere','Uèbsfir'),'Entra':('ˈɛntrə','Entra','Èntra'),
'RDS':('ɑː diː ɛs','R D S','ar di ès'),'IoT':('aɪ əʊ tiː','I O T','ai ou tì'),'BIM':('bɪm','bim','bim'),'cutover':('ˈkʌtəʊvə','cutover','càtouver'),'hypercare':('ˈhaɪpəkɛə','hypercare','àiperchèr'),'go-live':('ɡəʊ laɪv','go live','gòu làiv')}
for _k,(_i,_w,_s) in _M.items():
    if _k not in T: T[_k]=(_i,_w); RE['it'][_k]=_s
W=sorted((k for k in T if k in RE['it']),key=len,reverse=True); R=re.compile(r'(?<!\w)('+'|'.join(map(re.escape,W))+r')(s?)(?!\w)')
# 26 Dec 2026, from the Gemini reviews: words that the Italian voice read letter by letter or wrongly. MRI as Flavio Negri asked on 22 Dec: one word, "emerai"
for _k,_v in {'queue':('kjuː','queue','chiù'),'dead-letter queue':('dɛd ˈlɛtə kjuː','dead letter queue','ded lèter chiù'),'join':('dʒɔɪn','join','giòin'),'Done':('dʌn','done','dan'),"Awaab's Law":('əˈwɑːbz lɔː',"Awaab's Law",'Auàbs lo'),'Awaab’s Law':('əˈwɑːbz lɔː',"Awaab's Law",'Auàbs lo'),
'MRI Software':('ɛm ɑː aɪ ˈsɒftweə','M R I Software','emerài Sòftuer'),'template':('ˈtɛmpleɪt','template','tèmpleit'),'release':('rɪˈliːs','release','rilìis'),'cluster':('ˈklʌstə','cluster','clàster'),'backup':('ˈbækʌp','backup','bècap'),'sprint':('sprɪnt','sprint','sprint'),'gate':('ɡeɪt','gate','gheit')}.items():
    T[_k]=(_v[0],_v[1]); RE['it'][_k]=_v[2]
RE['it']['MRI']='emerài'; RE['it']['MRI Evolution']='emerài Evolùscion'
W=sorted((k for k in T if k in RE['it']),key=len,reverse=True); R=re.compile(r'(?<!\w)('+'|'.join(map(re.escape,W))+r')(s?)(?!\w)')
