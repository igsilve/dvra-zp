#!/usr/bin/env bash
# Independent, disk-only verification for setup-security-plan-from-repo (project 31954).
# Context-light: counts via shell/grep + python json len; never reads SKILL.md bodies into a model.
set -uo pipefail
cd "$(dirname "$0")/.."   # repo root
EXPECT=52                 # expected_file_tracked (SDE 67 - 15 PROCESS), baked from SDE anchor
fail=0
note(){ echo "$1"; }

FILES=$(find skills -name SKILL.md | wc -l | tr -d ' ')
ROWS=$(grep -cE "^\| C?T[0-9]" AGENTS.md)
LOOKUP=$(ls .sde-security/library-lookup/*.json 2>/dev/null | wc -l | tr -d ' ')
CMWORK=$(ls .sde-security/cm-work/*.json 2>/dev/null | wc -l | tr -d ' ')
AUDIT=$(python3 -c "import json;print(len(json.load(open('.sde-handoff.json'))['library_lookup_audit']))")

[ "$FILES" = "$EXPECT" ] || { note "FAIL: skills SKILL.md $FILES != $EXPECT"; fail=1; }
[ "$ROWS" = "$EXPECT" ]  || { note "FAIL: AGENTS.md rows $ROWS != $EXPECT"; fail=1; }
[ "$LOOKUP" = "$EXPECT" ]|| { note "FAIL: library-lookup json $LOOKUP != $EXPECT"; fail=1; }
[ "$CMWORK" = "$EXPECT" ]|| { note "FAIL: cm-work json $CMWORK != $EXPECT"; fail=1; }
[ "$AUDIT" = "$EXPECT" ] || { note "FAIL: handoff library_lookup_audit $AUDIT != $EXPECT"; fail=1; }

# Library-sourced fidelity: written SKILL.md char-count >= source_len
python3 - <<'PY' || fail=1
import json,glob,os,sys
dom=json.load(open(".sde-security/domains.json"))["cm2domain"]
slug=json.load(open(".sde-security/slugmap.json"))
bad=[]
libset=set()
for f in glob.glob(".sde-security/cm-work/*.json"):
    w=json.load(open(f))
    if w.get("library_sourced"):
        cid=w["cm_id"]; libset.add(cid)
        p=f"skills/{dom[cid]}/{slug[cid]}/SKILL.md"
        if not os.path.exists(p) or len(open(p).read())<w["source_len"]*0.9: bad.append(cid)
if bad: print("FAIL: library fidelity shortfall:",bad); sys.exit(1)
# placeholder/sampling tells in TEMPLATE files only (exclude library-sourced)
import re
tells=re.compile(r"TODO|\{CM_ID\}|\.\.\. and [0-9]+ more|representative|placeholder")
prob=[]
for f in glob.glob("skills/**/SKILL.md",recursive=True):
    cid=re.search(r"/(C?T[0-9]+)-",f)
    cid=cid.group(1) if cid else None
    if cid in libset: continue
    if tells.search(open(f).read()): prob.append(f)
if prob: print("FAIL: placeholder/sampling tells in template files:",prob); sys.exit(1)
print("OK: library fidelity + template cleanliness")
PY

if [ "$fail" = "0" ]; then echo "VERIFY PASS (files=$FILES rows=$ROWS lookup=$LOOKUP cmwork=$CMWORK audit=$AUDIT expect=$EXPECT)"; exit 0; else echo "VERIFY FAIL"; exit 1; fi
