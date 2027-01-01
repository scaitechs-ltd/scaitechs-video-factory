"""How each English term is said inside Italian, Spanish and French sentences, and the Azure document. Author: Flavio Negri."""
import re
from xml.sax.saxutils import escape
# term -> (British IPA for scoring, words an English voice reads correctly)
T={'Maximo Application Suite':('ˈmæksɪməʊ ˌæplɪˈkeɪʃən swiːt','Maximo Application Suite'),'IBM Maximo':('aɪ biː ɛm ˈmæksɪməʊ','I B M Maximo'),'Maximo':('ˈmæksɪməʊ','Maximo'),
'MRI Evolution':('ɛm ɑː aɪ ˌiːvəˈluːʃən','M R I Evolution'),'MRI':('ɛm ɑː aɪ','M R I'),'IBM':('aɪ biː ɛm','I B M'),'DB2':('diː biː tuː','D B two'),'ORACLE':('ˈɒrəkəl','Oracle'),'SQL SERVER':('ˈsiːkwəl ˈsɜːvə','sequel server'),'SQL':('ˈsiːkwəl','sequel'),
'Power BI':('ˈpaʊə biː aɪ','Power B I'),'BIRT':('bɜːt','birt'),'CAFM':('kæf ɛm','CAF M'),'EAM':('iː eɪ ɛm','E A M'),'API':('eɪ piː aɪ','A P I'),'REST':('ɹɛst','rest'),'SCAITECHS':('skaɪ tɛks','Sky Tecks'),'OpenShift':('ˈəʊpənʃɪft','OpenShift'),
'SFG20':('ɛs ɛf dʒiː ˈtwɛnti','S F G twenty'),'Azure':('ˈæʒə','Azure'),'workflow':('ˈwɜːkfləʊ','workflow'),'dashboard':('ˈdæʃbɔːd','dashboard'),'asset':('ˈæsɛt','asset')}
# spelling that makes a single-language voice say the English sound
RE={'it':{'Maximo Application Suite':'Màximo Applichéscion Suìt','IBM Maximo':'ai bi em Màximo','Maximo':'Màximo','MRI Evolution':'emàrai Evolùscion','MRI':'emàrai','IBM':'ai bi èm','DB2':'di bi tù','ORACLE':'Òracol','SQL SERVER':'sìcuel sèrver','SQL':'sìcuel','Power BI':'Pàuer bi ài','BIRT':'bërt','CAFM':'caf èm','EAM':'i ei èm','API':'ei pi ài','REST':'rest','SCAITECHS':'Scài tèks','OpenShift':'Òupen Scift','SFG20':'es ef gi tuènti','Azure':'Àjur','workflow':'uòrcflou','dashboard':'dèscbord','asset':'àsset'},
'es':{'Maximo Application Suite':'Máksimou Aplikéishon Suit','IBM Maximo':'ai bi em Máksimou','Maximo':'Máksimou','MRI Evolution':'em ar ai Evolúshon','MRI':'em ar ai','IBM':'ai bi em','DB2':'di bi tu','ORACLE':'Órakol','SQL SERVER':'síkuel sérver','SQL':'síkuel','Power BI':'Páuer bi ai','BIRT':'bert','CAFM':'kaf em','EAM':'i ei em','API':'ei pi ai','REST':'rest','SCAITECHS':'Skái teks','OpenShift':'Oupen Shift','SFG20':'es ef yi tuenti','Azure':'Áshur','workflow':'uórkflou','dashboard':'dáshbord','asset':'áset'},
'fr':{'Maximo Application Suite':'Maximo Applikéchone Souite','IBM Maximo':'aï bi emme Maximo','Maximo':'Maximo','MRI Evolution':'emme ar aï Évoloùchone','MRI':'emme ar aï','IBM':'aï bi emme','DB2':'di bi tou','ORACLE':'Orakeul','SQL SERVER':'sikouel seurveur','SQL':'sikouel','Power BI':'Paoueur bi aï','BIRT':'beurte','CAFM':'kaf emme','EAM':'i eï emme','API':'eï pi aï','REST':'reste','SCAITECHS':'Skaï tekse','OpenShift':'Openne Chifte','SFG20':'esse effe dji touènti','Azure':'Ajeure','workflow':'weurkflo','dashboard':'dachborde','asset':'assette'}}
W=sorted(T,key=len,reverse=True); R=re.compile(r'(?<!\w)('+'|'.join(map(re.escape,W))+r')(s?)(?!\w)')
# 26 Dec 2026: corrected by Flavio, native Italian, after listening to both voices. These win over every method above, in both Italian voices.
_s=lambda a:f'<sub alias="{a}">@</sub>'; _i=lambda p:f'<phoneme alphabet="ipa" ph="{p}">@</phoneme>'
_m=lambda a,b:(a,b)   # (Fiamma, the multilingual voices)
FIX={'it':{'db2':_s('di bi due'),'api':_s('éi pi ài'),'apis':_s('éi pi ài'),'aws':_s('a vu esse'),'azure':_i('ˈaʒur'),'dashboard':_i('ˈdaʃbɔrd'),'dashboards':_i('ˈdaʃbɔrd'),'asset':_s('àsset'),'assets':_s('àsset'),
'cutover':_s('cat over'),'file':_s('fàil'),'files':_s('fàil'),'maximo application suite':_s('Màximo Applichéscion Suìt'),'mri evolution':_m(_s('èm ar ài Evolùscion'),_s('emàrai Evolùscion')),'mri':_m(_s('èm ar ài'),_s('emàrai')),
'demo estates':_s('Dèmo Estéits'),'row stamp':_s('ròu stamp'),'rowstamp':_s('ròu stamp')}}
# 26 Dec 2026, films nw_503 to nw_550: new product names, said the English way (Flavio's rule). Not yet heard by Flavio.
_e=lambda a:(_s(a),'<lang xml:lang="en-GB">@</lang>')
FIX['it'].update({k:_e(v) for k,v in {'databricks':'Dèita Brics','datastage':'Dèita Stéig','sharepoint':'Scèr Pòint','onedrive':'Uàn Dràiv','snowflake':'Snòu Flèic','data factory':'Dèita Fàctori','unity catalog':'Iùniti Càtalog','managed instance':'Mànagid Ìnstans','azure devops':'Àjur Dèv Òps','devops':'Dèv Òps','jira':'Gìra','cloud pak':'Clàud Pak','powercenter':'Pàuer Sènter','ssis':'ès ès ài ès','nvarchar':'èn vàrciar'  ,'git':'ghit','github':'ghit hab','deployment':'deplòiment','ovn':'ò vi èn'}.items()})
FIX['it']['lakebridge']=('<phoneme alphabet="ipa" ph="ˈleikbridʒ">@</phoneme>','<lang xml:lang="en-GB">@</lang>')
# 1 Jan 2027, testing films: English names and terms, said the English way.
FIX['it'].update({k:_e(v) for k,v in {'your systems, our word':'Iòr Sìstems, Àuar Uòrd','quillmarsh university':'Quìlmarsc Iunivèrsiti','quillmarsh':'Quìlmarsc','northmere energy':'Nòrtmir Ènergi','northmere':'Nòrtmir','servicenow':'Sèrvis Nàu','service desk':'sèrvis dèsk','go-live':'gou làiv','xray':'Èx Rèi','zephyr':'Zèfir','elm':'Elm',
'test plans':'Tèst Plèns','azure test plans':'Àjur Tèst Plèns','azure boards':'Àjur Bòrds','boards':'Bòrds','azure pipelines':'Àjur Pàiplains','pipelines':'Pàiplains','pipeline':'pàiplain','owen':'Òuen','damson':'Dèmson','rhona':'Ròna','hollis':'Hòllis','isla':'Àila','hal':'Hel','jmeter':'Gèi Mìter','apache jmeter':'Apàci Gèi Mìter','apache airflow':'Apàci Èrflou','airflow':'Èrflou',
'playwright':'Plèirait','postman':'Pòustman','k6':'chèi six','selenium':'Selìnium','cypress':'Sàipres','pytest':'pài tèst','junit':'Gèi iùnit','junit xml':'Gèi iùnit, ics èmme èlle','xml':'ics èmme èlle','testrail':'Tèst Rèil','qtest':'chiù tèst','practitest':'Pràcti Tèst','qmetry':'chiù mètri','smartbear':'Smàrt Bèr','tricentis tosca':'Traisèntis Tòsca','tricentis':'Traisèntis','opentext functional testing':'Òpen Tèxt Fànscional Tèsting','opentext':'Òpen Tèxt',
"o'testley":'Ò Tèstli','jane smith':'Gèin Smit','smith':'Smit','cedar':'Sìdar','fenella':'Fenèlla','wenna':'Uènna','claire':'Clèr','camunda':'Camùnda','machine learning':'mascìn lèrning','information commission':'Informèscion Commìscion','automated test framework':'Otomèited Tèst Frèimuork','test management':'Tèst Mènagment','framework':'frèimuork','arkwell':'Àrcuel','brandreth':'Brèndret','shift-left':'scift lèft',
'business case':'bìsnes chèis','resolved':'risòlvd','closed':'clòusd','relates to':'rilèits tu','in service':'in sèrvis','in store':'in stòr','query':'quèri','batch':'bèc','build':'bild','screenshot':'scrìnsciot','database':'datab\u00e8is','offline':'offlàin','password':'pàssuord','account':'accàunt','erp':'è èrre pi','csv':'ci èsse vu','team':'tim'}.items()})
for _k,_p in (('quillmarsh university','ˈkwilmarʃ juniˈvɛrsiti'),('quillmarsh','ˈkwilmarʃ')): FIX['it'][_k]=(_i(_p),'<lang xml:lang="en-GB">@</lang>')
FR={l:re.compile(r'(?<!\w)('+'|'.join(map(re.escape,sorted(d,key=len,reverse=True)))+r')(?!\w)',re.I) for l,d in FIX.items() if d}
LOC={'it':'it-IT','es':'es-ES','fr':'fr-FR'}
def fx(l,k,v): x=FIX[l][k]; return x if isinstance(x,str) else x['Multi' in v]
def body(t,lang,mode,voice=''):
    def f(m):
        k=m[1]
        if mode=='plain': return escape(m[0])
        if mode=='lang': return f'<lang xml:lang="en-GB">{escape(T[k][1])}{m[2]}</lang>'
        if mode=='langus': return f'<lang xml:lang="en-US">{escape(T[k][1])}{m[2]}</lang>'
        if mode=='ipa': return f'<phoneme alphabet="ipa" ph="{T[k][0]}">{escape(m[0])}</phoneme>'
        return f'<sub alias="{escape(RE[lang][k])}">{escape(m[0])}</sub>'
    if lang in FR:
        out='';p=0
        for m in FR[lang].finditer(t): out+=body_(t[p:m.start()],lang,mode,f)+fx(lang,m[1].lower(),voice).replace('@',escape(m[0])); p=m.end()
        return out+body_(t[p:],lang,mode,f)
    return body_(t,lang,mode,f)
def body_(t,lang,mode,f):
    out='';p=0
    for m in R.finditer(t): out+=escape(t[p:m.start()])+f(m); p=m.end()
    return out+escape(t[p:])
def doc(t,lang,voice,mode,rate='-4%'):
    x=f'<prosody rate="{rate}">{body(t,lang,mode,voice)}</prosody>'
    if mode.startswith('lang'): x=f'<lang xml:lang="{LOC[lang]}">{x}</lang>'
    return f'<speak version="1.0" xmlns="http://www.w3.org/2001/10/synthesis" xmlns:mstts="http://www.w3.org/2001/mstts" xml:lang="{LOC[lang]}"><voice name="{voice}">{x}</voice></speak>'
