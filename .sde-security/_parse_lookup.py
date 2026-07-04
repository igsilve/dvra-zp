import json,re,sys,datetime
pool=[p.strip().lower() for p in json.load(open(".sde-security/technology-pool.json"))]
poolset=set(pool)
# alias groups: map normalized variants to a canonical presence check
NODE_GROUP={"node.js","node","express","node.js (server-side javascript)"}
PY_GROUP={"python","python/django","python/flask"}
def pool_has(group): return any(x in poolset for x in group)
def match_suffix(suffix):
    s=suffix.strip().lower()
    # direct
    if s in poolset: return True
    # alias groups
    if s in PY_GROUP and pool_has(PY_GROUP): return True
    if s in NODE_GROUP and pool_has(NODE_GROUP): return True
    return False

def process(fpath, batch_ids):
    d=json.load(open(fpath))
    now=datetime.datetime.now().astimezone().isoformat()
    resp={e["reference_id"]:e for e in d["composite_response"]}
    out=[]
    all_suffixes=set()
    for cid in batch_ids:
        e=resp.get(cid)
        rec={"cm_id":cid,"endpoint":f"library/tasks/{cid}/amendments/","queried_at":now,
             "amendment_id":None,"matched_tech":None,"retry_count":0}
        if e is None:
            rec["http_status"]=0; rec["result"]="TEMPLATE_API_ERROR"
        else:
            st=e["http_status_code"]; rec["http_status"]=st
            body=e.get("body",{}) if isinstance(e.get("body"),dict) else {}
            results=body.get("results",[]) or []
            matches=[]
            for a in results:
                m=re.match(rf"^{re.escape(cid)} - SKILL\.md - (.+)$", a.get("title",""))
                if m:
                    suf=m.group(1).strip(); all_suffixes.add(suf)
                    matches.append((suf,a.get("id")))
            if st==404: rec["result"]="TEMPLATE_404"
            elif st!=200: rec["result"]="TEMPLATE_API_ERROR"
            else:
                chosen=None
                for suf,aid in matches:
                    if match_suffix(suf): chosen=(suf,aid); break
                if chosen:
                    rec["result"]="LIBRARY_SOURCED"; rec["matched_tech"]=chosen[0]; rec["amendment_id"]=chosen[1]
                else:
                    rec["result"]="TEMPLATE_NO_MATCH"
                rec["_skillmd_suffixes"]=[s for s,_ in matches]
        json.dump({k:v for k,v in rec.items() if not k.startswith("_")}, open(f".sde-security/library-lookup/{cid}.json","w"))
        out.append(rec)
    return out, all_suffixes

if __name__=="__main__":
    fpath=sys.argv[1]; batch_ids=sys.argv[2].split(",")
    out,suf=process(fpath,batch_ids)
    for r in out:
        tag=r["result"]
        extra=f" ({r['matched_tech']}, {r['amendment_id']})" if r["result"]=="LIBRARY_SOURCED" else (f" [skillmd suffixes: {r.get('_skillmd_suffixes')}]" if r.get('_skillmd_suffixes') else "")
        print(f"[PROGRESS] {r['cm_id']}: {tag}{extra}")
    print("ALL SKILL.md SUFFIXES SEEN THIS BATCH:", sorted(suf))
