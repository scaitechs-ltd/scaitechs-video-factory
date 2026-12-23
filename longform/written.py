"""Captions show terms as they are written, not as they are spelled out for the voice. Only the caption file uses this; the listening check keeps the spoken words."""
import re
PH={'Sky Tecks':'SCAITECHS','D B two U cluster':'Db2uCluster','D B two U instance':'Db2uInstance','D B two look':'db2look','Duck D B':'DuckDB','D B two':'DB2','S three':'S3','S four HANA':'S/4HANA','Dynamics three sixty-five':'Dynamics 365',
    'S Q Lite':'SQLite','I Doc':'IDoc','I Docs':'IDocs','B zero one':'B01','B three C':'B3C','B X two':'bx2','B S eleven ninety-two':'BS 1192','Google Net':'GoogLeNet','dot L I C':'.lic'}
PH=sorted(((k.split(),v) for k,v in PH.items()),key=lambda x:-len(x[0])); END=re.compile(r"^(.*?)((?:['’]s)?[.,;:?!\"”’)]*)$")
def written(W):
    """W: [[word, time, end mark], ...]; joined words keep the time of the first and the end mark of the last"""
    o=[];i=0
    while i<len(W):
        for p,v in PH:
            w=[x[0] for x in W[i:i+len(p)]]
            if len(w)==len(p) and w[:-1]==p[:-1] and END.match(w[-1])[1]==p[-1]: n=len(p);v+=END.match(w[-1])[2];break
        else:
            n=0
            while i+n<len(W) and re.fullmatch('[A-Z]',W[i+n][0]): n+=1
            if n and i+n<len(W) and re.fullmatch(r"[A-Z](?:['’]?s)?[.,;:?!]*",W[i+n][0]): n+=1
            if n>=2: v=''.join(x[0] for x in W[i:i+n])
            else: n=1;v=W[i][0]
        o.append([v,W[i][1],W[i+n-1][2]]); i+=n
    return o
