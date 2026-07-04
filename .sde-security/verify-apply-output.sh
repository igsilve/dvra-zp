#!/usr/bin/env bash
# Independent, disk-only verification for the apply-security-fixes run (dvra-zp).
# Counts via grep/python parsing only; never reads file BODIES into model context.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 2

AGENTS="AGENTS.md"
NOTE_POSTED=".sde-security/apply/note_posted.tsv"
NOTE_COUNTS=".sde-security/apply/note_counts.tsv"
AUDIT=".sde-security/apply/audit_records.json"
SCOPED_TOTAL=52
fail=0
err() { echo "VERIFY FAIL: $*"; fail=1; }

# 1) Ledger terminal-status count == SCOPED_TOTAL
term=$(grep -cE '^\|\s*(CT|T)[0-9]+\s*\|.*\|\s*(Applied|Documented|Skipped)\s*\|' "$AGENTS")
echo "terminal-status ledger rows: $term (expected $SCOPED_TOTAL)"
[ "$term" -eq "$SCOPED_TOTAL" ] || err "terminal-status shortfall ($term != $SCOPED_TOTAL)"

# 2) No Pending rows remain among CM rows
pending=$(grep -cE '^\|\s*(CT|T)[0-9]+\s*\|.*\|\s*Pending\s*\|' "$AGENTS")
echo "pending CM rows: $pending"
[ "$pending" -eq 0 ] || err "$pending CM row(s) still Pending"

# 3) ledger CM rows == SKILL.md files on disk
skillfiles=$(find skills -path 'skills/*/*/SKILL.md' -type f | wc -l | tr -d ' ')
cmrows=$(grep -cE '^\|\s*(CT|T)[0-9]+\s*\|' "$AGENTS")
echo "SKILL.md files: $skillfiles | ledger CM rows: $cmrows"
[ "$skillfiles" -eq "$cmrows" ] || err "SKILL.md files ($skillfiles) != ledger CM rows ($cmrows)"

# 4/5/6) note coverage (run markers) + surviving-source, via python (disk-only)
python3 - "$AGENTS" "$NOTE_POSTED" "$NOTE_COUNTS" "$AUDIT" << 'PYEOF'
import json,re,sys,os
agents,note_posted,note_counts,audit=sys.argv[1:5]
status={}
for l in open(agents):
    m=re.match(r'^\|\s*((?:CT|T)\d+)\s*\|', l)
    if m:
        cols=[c.strip() for c in l.split("|")]; status[cols[1]]=cols[6]
mark={}
for l in open(note_posted):
    if not l.strip(): continue
    p=l.split("\t"); mark[p[0]]=(p[1],p[2])
counts={}
for l in open(note_counts):
    if not l.strip(): continue
    p=l.split("\t"); counts[p[0]]=int(p[1]) if p[1] not in ("None","") else 0
recs={r["id"]:r for r in json.load(open(audit))["records"]}
rc=0
for cid,st in status.items():
    # note run-marker present and matches status
    want="[AI-Applied]" if st=="Applied" else "[AI-Documented]"
    m=mark.get(cid)
    if not m or m[1]!=want:
        print(f"VERIFY FAIL: {cid} missing/incorrect run-marker note (want {want}, got {m})"); rc=1
    if counts.get(cid,0) < 1:
        print(f"VERIFY FAIL: {cid} note_count < 1 in SDE"); rc=1
    # surviving-source for Applied
    if st=="Applied":
        fm=recs.get(cid,{}).get("files_modified",[])
        if not fm:
            print(f"VERIFY FAIL: Applied {cid} has no files_modified"); rc=1
        real=0
        for f in fm:
            if f.startswith("security/") or f.startswith(".sde-security/"):
                print(f"VERIFY FAIL: {cid} file under scratch dir: {f}"); rc=1; continue
            if re.search(r'_(secure|fixed|safe)\.|/batch_', f):
                print(f"VERIFY FAIL: {cid} alternative file: {f}"); rc=1; continue
            if os.path.exists(f): real+=1
            else: print(f"VERIFY FAIL: {cid} files_modified missing on disk: {f}"); rc=1
        if real==0:
            print(f"VERIFY FAIL: Applied {cid} has zero surviving source files"); rc=1
sys.exit(rc)
PYEOF
[ $? -eq 0 ] || fail=1

# 7) No alternative/parallel output files
alt=$(find . -path ./node_modules -prune -o -path ./.git -prune -o \
   \( -name '*_secure.*' -o -name '*_fixed.*' -o -name '*_safe.*' -o -name 'batch_*' \) -print 2>/dev/null)
[ -z "$alt" ] || err "alternative files present: $alt"

if [ "$fail" -eq 0 ]; then
  echo "VERIFY PASS"
  exit 0
else
  echo "VERIFY FAIL: see reasons above"
  exit 1
fi
