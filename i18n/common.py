"""Shared pieces for the Italian, Spanish and French narration. Author: Flavio Negri."""
import json,os,re,sys,hashlib
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0,ROOT+'/tools')
import v4_narration as v4
LANG={'it':'Italian','es':'Spanish','fr':'French'}
LOC={'it':'it-IT','es':'es-ES','fr':'fr-FR'}
# spoken spellings in the English scripts go back to the written form before translating
BACK=[(r'\bSky Tecks\b','SCAITECHS'),(r'\bCAF-M\b','CAFM'),(r'\bC A F M\b','CAFM'),(r'\bD B two\b','DB2'),(r'\bA P I s\b','APIs'),(r'\bS F G twenty\b','SFG20'),(r'\bSQL Server\b(?! (?:Reporting|Integration|Management|Analysis))','SQL SERVER'),(r'\bOracle\b','ORACLE'),(r'\bDb2\b','DB2')]
SP=re.compile(r'\b(P P M|I W M S|S S R S|F M E A|T L S|S S L|F T P|J M S|H T T P S|J S O N|A P I|A I|F M|G F|R F|A P M|O S L C|M X A P I|B M X A A|A L M|E A M|U T C|V R F|H S E|P O)\b')
TERMS=['Maximo Application Suite','IBM Maximo','Maximo Manage','Maximo','MRI Evolution','MRI Software','MRI Concept','MRI Evo','MRI','IBM','DB2','ORACLE','SQL SERVER','SQL','PL/SQL','Power BI','Microsoft','Azure','AWS','OpenShift','Red Hat','BIRT','Cognos','Java','JavaScript','Python','Kafka','WebSphere','REST','API','APIs','MCP','MxLoader','SFG20','CAFM','EAM','IWMS','PPM','SCAITECHS','JSON','XML','ETL','RDS','EC2','S3','Aurora','Snowflake','AppPoints','Cloud Pak','SSRS','Kubernetes','MIF','OSLC','Start Center','Start Centers','Condition Insight','Integrity Checker','MAXOBJECT','MAXATTRIBUTE','MAXRELATIONSHIP','MAXSEQUENCE','NVL','DECODE','COALESCE','SYSDATE','GETDATE','ROWNUM','ISNULL','IOPS','HADR','ISO','Uniclass','Ada','Mark','Mei','Excel','Word','Copilot','Fabric']
def norm(t):
    for a,b in BACK: t=re.sub(a,b,t)
    t=SP.sub(lambda m:m[1].replace(' ',''),t); t=re.sub(r'\bUPPER\b','UPPER',t); return re.sub(r'\s+',' ',t).strip()
def units(key):
    d=f'{ROOT}/episodes/{key}/v4/narration.md'; meta,pres,parts=v4.parse(open(d,encoding='utf8').read()); fx=[]
    f=f'{ROOT}/i18n/fixes/{key}.json'
    if os.path.exists(f): fx=json.load(open(f))
    U=[]
    for p in parts:
        k=0
        for spk,paras,sect in p['blocks']:
            for i,x in enumerate(paras):
                x=v4.clean(x)
                for o,n in fx: x=x.replace(v4.clean(o),v4.clean(n))
                k+=1; t=norm(x); U.append(dict(id=f"p{p['n']}_{k:02d}",part=p['n'],spk='C' if spk=='CHALLENGER' else 'P',sect=bool(sect and i==0),en=t,h=hashlib.sha1(t.encode()).hexdigest()[:10]))
    if not pres:
        n=[b[0] for p in parts for b in p['blocks'] if b[0] in v4.PRESENTERS]; pres=max(set(n),key=n.count) if n else 'ADA'
    return pres.title(),U
def terms_in(t): 
    out=[];s=t
    for w in sorted(TERMS,key=len,reverse=True):
        r=re.compile(r'(?<![\w])'+re.escape(w)+r'(?![\w])')
        if r.search(s): out.append(w); s=r.sub(' ',s)
    return out
EN=re.compile(r"\b(the|and|with|that|this|which|because|your|when|from|have|will|would|should|there|they|what|every|before|after)\b",re.I)
ENDS='.?!:…»"”)'
def check(en,tr,lang):
    """Non-AI checks. Returns the list of faults."""
    e=[]
    if not tr.strip(): return ['empty']
    for w in terms_in(en):
        if w in('Word','Excel') : continue
        if not re.search(r'(?<!\w)'+re.escape(w.rstrip('s') if w in('APIs','Start Centers','AppPoints') else w)+r's?(?!\w)',tr): e.append(f'"{w}" must appear unchanged')
    a=sorted(re.findall(r'\d+(?:[.,]\d+)*',en)); b=sorted(re.findall(r'\d+(?:[.,]\d+)*',tr)); nz=lambda L:sorted(re.sub(r'[.,]','',x) for x in L)
    if nz(a)!=nz(b):
        miss=[x for x in nz(a) if x not in nz(b)]
        if miss: e.append(f'numbers changed or missing: {miss}')
    r=len(tr)/max(1,len(en))
    if len(en)>60 and not (.7 if len(en)<160 else .78)<r<(1.65 if len(en)<160 else 1.5): e.append(f'length is {r:.2f} times the English: something is missing or added')
    if len(EN.findall(tr))>=3+len(tr)//200: e.append('English sentences left')
    if re.search(r'[*_#<>{}\[\]]|\bSky Tecks\b|\n',tr): e.append('formatting characters or line breaks')
    if re.search(r'[\u0400-\u9fff]',tr): e.append('foreign characters')
    if tr.strip()[-1] not in ENDS and en.strip()[-1] in ENDS: e.append('no final punctuation')
    if re.search(r'\s[,.](?:\s|$)',tr) or (lang!='fr' and re.search(r'\s[;:?!]|[¿¡]\s',tr)): e.append('space before punctuation')
    ns,nt=len(re.findall(r'[.?!](?:\s|$)',en)),len(re.findall(r'[.?!](?:\s|$)',tr))
    if nt<ns*.6-1: e.append(f'{ns} English sentences became {nt}')
    if en.rstrip().endswith('?')!=tr.rstrip().endswith('?'): e.append('question or statement changed')
    bad={'it':r'\b(tu|tuo|tua|tuoi|tue|puoi|devi|Lei|assett|attrezzatura asset)\b','es':r'\b(tú|tu|tus|puedes|debes|tienes|vosotros|vuestr\w+|ordenador portatil|archivo de datos base)\b','fr':r'\b(tu|toi|ton|ta|tes|peux|dois)\b'}[lang]
    m=re.search(bad,tr)
    if m and not(lang=='it' and m[0]=='Lei'): e.append(f'wrong form of address: "{m[0]}"')
    return e
def tidy(t,lang):
    t=' '.join(t.replace('\u00a0',' ').replace('\u202f',' ').split()); t=re.sub(r'\s+([,.…)])',r'\1',t); t=re.sub(r'([¿¡(])\s+',r'\1',t)
    if lang=='fr': t=re.sub(r'\s*([;:?!])(?=\s|$|»)',r' \1',t)
    else: t=re.sub(r'\s+([;:?!])',r'\1',t)
    return t
GLOSS={'it':"""asset = asset (masculine, plural asset); asset register = registro degli asset; work order = ordine di lavoro; location = ubicazione (in Maximo) / posizione; job plan = piano di lavoro; preventive maintenance = manutenzione preventiva; PM (Maximo record) = PM; planned preventive maintenance = manutenzione preventiva programmata; helpdesk, workflow, dashboard, report, database, query, server, backup, go-live, cutover, hypercare, audit trail, deployment, cluster, pod, storage, join, index (= indice), view (= vista), table (= tabella), column (= colonna), row (= riga); upgrade = aggiornamento or upgrade; root cause = causa radice; reconciliation = riconciliazione; data migration = migrazione dei dati; surveyor (person who walks the site and records assets) = rilevatore, never geometra; caller = chi chiama; housing provider = ente gestore di alloggi; statutory = obbligatorio per legge; site = sito; contractor = appaltatore; supervisor = responsabile; technician = tecnico; estate = patrimonio immobiliare; plant room = locale tecnico; boiler = caldaia; chiller = gruppo frigorifero; meter = contatore; facilities management = facility management; compliance = conformità; script = script; spreadsheet = foglio di calcolo; support = assistenza; stakeholder = stakeholder; AI-generated presenter = presentatrice/presentatore creata/o con l'intelligenza artificiale; affiliated = affiliata""",
'es':"""asset = activo; asset register = registro de activos; work order = orden de trabajo; location = ubicación; job plan = plan de trabajo; preventive maintenance = mantenimiento preventivo; PM (Maximo record) = PM; planned preventive maintenance = mantenimiento preventivo planificado; helpdesk = helpdesk; workflow = workflow; dashboard = dashboard or panel; report = informe; database = base de datos; query = consulta; server = servidor; backup = copia de seguridad; go-live, cutover, hypercare stay in English; audit trail = pista de auditoría; deployment = despliegue; cluster = clúster; storage = almacenamiento; index = índice; view = vista; table = tabla; column = columna; row = fila; upgrade = actualización; root cause = causa raíz; reconciliation = conciliación; data migration = migración de datos; surveyor (person who walks the site and records assets) = técnico de inventario, never topógrafo; caller = quien llama; housing provider = entidad de vivienda; statutory = obligatorio por ley; site = sede; contractor = contratista; technician = técnico; estate = parque inmobiliario; plant room = sala técnica; boiler = caldera; chiller = enfriadora; meter = contador; facilities management = facility management; compliance = cumplimiento; spreadsheet = hoja de cálculo; support = soporte; AI-generated presenter = presentadora/presentador creada/o con inteligencia artificial; affiliated = vinculada""",
'fr':"""asset = actif (équipement when a single machine is meant); asset register = registre des actifs; work order = bon de travail; location = emplacement; job plan = gamme de maintenance; preventive maintenance = maintenance préventive; PM (Maximo record) = PM; planned preventive maintenance = maintenance préventive planifiée; helpdesk = helpdesk; workflow = workflow; dashboard = tableau de bord; report = rapport; database = base de données; query = requête; server = serveur; backup = sauvegarde; go-live, cutover, hypercare stay in English; audit trail = piste d'audit; deployment = déploiement; cluster = cluster; storage = stockage; index = index; view = vue; table = table; column = colonne; row = ligne; upgrade = mise à niveau; root cause = cause racine; reconciliation = rapprochement; data migration = migration des données; surveyor (person who walks the site and records assets) = technicien de relevé, never géomètre; caller = la personne qui appelle; housing provider = bailleur social; statutory = réglementaire; site = site; contractor = prestataire; technician = technicien; estate = parc immobilier; plant room = local technique; boiler = chaudière; chiller = groupe froid; meter = compteur; facilities management = facility management; compliance = conformité; spreadsheet = tableur or feuille de calcul; support = support; AI-generated presenter = présentatrice/présentateur créé(e) par intelligence artificielle; affiliated = affiliée"""}
ADDR={'it':'Address the audience as "voi" (vedete, potete), never "tu" or "Lei".','es':'Address the audience as "ustedes" for a group or "usted" (puede, vea), never "tú" or "vosotros".','fr':'Address the audience as "vous", never "tu".'}
