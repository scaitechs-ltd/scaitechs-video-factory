#!/usr/bin/env python3
"""v3: keep product names whole across lines and cues; never joins across sentence punctuation (fixes v2 'Maximo: / Manage' case)."""
import sys, re, os, importlib.util
spec=importlib.util.spec_from_file_location("f1",os.path.join(os.path.dirname(os.path.abspath(__file__)),"fix_srt_names.py")); f1=importlib.util.module_from_spec(spec); spec.loader.exec_module(f1)
PH=["Azure Red Hat OpenShift","Maximo Application Suite","Red Hat OpenShift","Maximo Integration Framework","Maximo Asset Management",
 "software product compatibility report","Cloud Pak for Data","DB2 Warehouse","Maximo Manage","IBM Maximo","SQL Server","IBM Support",
 "Cognos Analytics","Integrity Checker","Database Configuration","Azure SQL","Amazon RDS","Oracle Database",
 "Amazon RDS for SQL Server","Amazon RDS for Oracle","Amazon RDS for DB2","Amazon RDS Custom","Azure Files Premium","Azure NetApp Files",
 "Azure Database for PostgreSQL","Azure SQL Managed Instance","Azure SQL Database","Amazon Elastic Kubernetes Service","Azure Kubernetes Service",
 "Red Hat OpenShift Service on AWS","Amazon EBS","Amazon EFS","Amazon FSx","Premium SSD","Oracle Database@Azure","REST import file","REST API","Liberty JMS","IBM MQ"]
PH.sort(key=lambda s:-len(s.split()))
f1.PHRASES=PH
def main(src,dst):
    blocks=open(src,encoding="utf-8").read().strip().split("\n\n")
    cues=[[L[0],L[1]," ".join(L[2:]).split()] for L in (b.split("\n") for b in blocks)]
    clean=lambda w:re.sub(r"[^\w]","",w)
    for i in range(len(cues)-1):
        for p in PH:
            pw=p.split()
            for j in range(1,len(pw)):
                a=cues[i][2]; b=cues[i+1][2]
                if len(a)<j or len(b)<len(pw)-j: continue
                head=a[-j:]; tail=b[:len(pw)-j]
                if [clean(x) for x in head]!=pw[:j] or [clean(x) for x in tail]!=pw[j:]: continue
                if any(re.search(r"[.:;,!?]$",x) for x in head): continue   # sentence/clause boundary: not a split name
                if len(a)>j: cues[i][2]=a[:-j]; cues[i+1][2]=head+b
                else: cues[i][2]=a+tail; cues[i+1][2]=b[len(pw)-j:]
    out=[];mx=0
    for n,t,w in cues:
        lines=f1.wrap(w,42 if len(" ".join(w))>60 else 60); mx=max(mx,*map(len,lines)); out.append("\n".join([n,t]+lines))
    open(dst,"w",encoding="utf-8").write("\n\n".join(out)+"\n"); print(dst,"max line",mx)
if __name__=="__main__": main(sys.argv[1],sys.argv[2])
