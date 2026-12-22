"""The instructions for translator and reviewer. Author: Flavio Negri."""
import json,common as c
SCHEMA={'type':'OBJECT','properties':{'items':{'type':'ARRAY','items':{'type':'OBJECT','properties':{'id':{'type':'STRING'},'it':{'type':'STRING'},'es':{'type':'STRING'},'fr':{'type':'STRING'}},'required':['id','it','es','fr']}}},'required':['items']}
RULES=f"""LANGUAGES: Italian of Italy, Spanish of Spain, French of France. Each is written by a native scriptwriter, straight from the English, never one from another.
VOICE: spoken by a presenter to a professional audience. It must sound as if it had been conceived in that language: warm, quick, witty, concrete, with the same short sentences, surprises, pauses and punch lines as the English. Say it aloud in your head: anything a native speaker would not say aloud is wrong. No bureaucratic phrases, no literal idioms, no padding. Length about the same as the English, at most 15% longer.
FACTS: every fact, number, condition, warning and disclaimer stays. Nothing added, nothing softened.
FORM OF ADDRESS: Italian "voi" (never "tu" or "Lei"); Spanish "ustedes" or "usted" (never "tú" or "vosotros"); French "vous". Use the pronoun itself sparingly.
KEEP IN ENGLISH, unchanged and never inflected: product, company, system, language and standard names, SQL keywords, table, column and field names, screen and menu names of the products, acronyms (Maximo, IBM Maximo, Maximo Application Suite, MRI Evolution, DB2, ORACLE, SQL SERVER, SQL, Power BI, BIRT, Cognos, CAFM, EAM, API, REST, SFG20, OpenShift, Java, SCAITECHS), and only these ordinary IT words: workflow, dashboard, database (it), helpdesk, go-live, cutover, hypercare, cluster (it, fr), pod, join, server (it), report (it), query (it), backup (it), script, dashboard. TRANSLATE every other common word: building, site, floor, room, location, contract, record, field, lookup table, stock room, wing, asset (es activo, fr actif or équipement; it stays asset) and so on.
NUMBERS: digits stay digits. Numbers, codes and versions spelt out in English words are spelt out in words of the target language, the way a local expert says them ("ISO nineteen six fifty" -> ISO diciannove sei cinquanta / ISO diecinueve seis cincuenta / ISO dix-neuf mille six cent cinquante; "B one" -> B uno / B uno / B un; "seven point six" -> sette punto sei / siete punto seis / sept point six).
GENDER: Ada and Mei are women, Mark is a man. "Flavio" must never appear.
PUNCTUATION guides the voice: use commas, full stops and question marks for rhythm; no brackets, no dashes in chains, no semicolons in series, no markdown, no line breaks. French spacing before ? ! : ; .
TERMS Italian: {c.GLOSS['it']}
TERMS Spanish: {c.GLOSS['es']}
TERMS French: {c.GLOSS['fr']}"""
def translate(keys):
    S="You are the head of localisation of a publisher of professional video training on asset management, databases and enterprise systems, leading three award-winning native scriptwriters.\nTranslate the narration below from British English into Italian, Spanish and French.\n"+RULES+"\nBefore answering, silently draft, read aloud, and improve each paragraph once. Return JSON: {\"items\":[{\"id\":...,\"it\":...,\"es\":...,\"fr\":...}]}, one item for each id, same order, none missing."
    U=''
    for k in keys:
        p,u=c.units(k); U+=f'\nVIDEO {k}. Presenter: {p}. Lines marked C are a colleague asking a challenging question.\n'+'\n'.join(f"{k}:{x['id']}{' C' if x['spk']=='C' else ''} | {x['en']}" for x in u)+'\n'
    return S,U+'\nIn "id" write the part before the bar without the C.'
