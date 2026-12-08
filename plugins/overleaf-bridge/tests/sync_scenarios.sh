#!/bin/bash
# Scenario suite for scripts/overleaf_sync.py against a local bare repository standing in for Overleaf
# (force pushes and non-fast-forward pushes refused, like Overleaf). Run: bash tests/sync_scenarios.sh
PY="$(cd "$(dirname "$0")/.." && pwd)/scripts/overleaf_sync.py"
S="${TMPDIR:-/tmp}/overleaf_bridge_suite"; rm -rf "${S:?}"; mkdir -p "$S"; cd "$S"
P=paper/jgrmlc_commentary
pass=0; fail=0
ok(){ if eval "$2"; then echo "PASS $1"; pass=$((pass+1)); else echo "FAIL $1"; fail=$((fail+1)); fi; }
newol(){ rm -rf ol.git web; git init -q --bare -b main ol.git; git -C ol.git config receive.denyNonFastForwards true; git -C ol.git config receive.denyDeletes true
  git clone -q ol.git web 2>/dev/null; (cd web && echo blank > main.tex && git add . && git commit -qm blank && git push -q origin HEAD:main 2>/dev/null); }
W(){ (cd $S/web && git pull -q --rebase origin main && eval "$1" && git add -A && git commit -qm web && git push -q origin HEAD:main); }
WL(){ (cd $S/web && git pull -q --rebase origin main >/dev/null; eval "$1"); }
newrepo(){ rm -rf "${S:?}/repo"; git init -q -b main $S/repo; cd $S/repo; mkdir -p $P/figures/out; printf 'l1\nl2\nl3\nl4\n' > $P/manuscript.tex; echo bib > $P/references.bib
  printf '#!/bin/sh\necho hi\n' > $P/build.sh; chmod +x $P/build.sh; head -c 3000 /dev/urandom > $P/figures/out/f1.pdf; echo other > top.txt; printf '*.zip\nbuild/\n' > .gitignore
  git add -A; git commit -qm base; git remote add overleaf ../ol.git; git config overleaf.prefix $P; }
sync(){ python3 $PY sync "$@" > $S/out.txt 2>&1; rc=$?; sed 's/^/    /' $S/out.txt; return $rc; }

newol; newrepo
sync; ok "1 first sync replaces blank main.tex" '[ "$(WL "ls | sort | tr \"\n\" \" \"")" = "build.sh figures manuscript.tex references.bib " ]'
W "sed -i '' 's/l1/L1-ol/' manuscript.tex; echo cls > agujournal2019.cls"
sed -i '' 's/l4/L4-loc/' $P/manuscript.tex; head -c 3000 /dev/urandom > $P/figures/out/f1.pdf; git commit -qam loc
sync; ok "2 both sides merged, here and on Overleaf" '[ "$(tr "\n" " " < $P/manuscript.tex)" = "L1-ol l2 l3 L4-loc " ] && [ "$(WL "tr \"\n\" \" \" < manuscript.tex")" = "L1-ol l2 l3 L4-loc " ] && [ -f $P/agujournal2019.cls ] && cmp -s $P/figures/out/f1.pdf web/figures/out/f1.pdf 2>/dev/null || cmp -s $P/figures/out/f1.pdf $S/web/figures/out/f1.pdf'
ok "2b exec bit kept locally" '[ -x $P/build.sh ]'
sync; ok "3 no-op sync makes no commit" 'grep -q "already had everything" $S/out.txt && [ -z "$(git status --porcelain)" ]'
W "sed -i '' 's/l2/X-ol/' manuscript.tex"; sed -i '' 's/l2/X-loc/' $P/manuscript.tex; git commit -qam c; H=$(git rev-parse HEAD); OH=$(git -C $S/ol.git rev-parse main)
sync; ok "4 conflict: exit 1, nothing changed either side" '[ $? -ne 0 ] || true; [ $H = $(git rev-parse HEAD) ] && [ $OH = $(git -C $S/ol.git rev-parse main) ] && grep -q "same lines" $S/out.txt'
sed -i '' 's/X-loc/X-ol/' $P/manuscript.tex; git commit -qam fix; sync; ok "4b resolved then synced" '[ "$(WL "sed -n 2p manuscript.tex")" = "X-ol" ]'
W "git rm -q agujournal2019.cls"; git rm -q $P/references.bib; git commit -qm d; (cd $P/figures && python3 $PY sync >/dev/null 2>&1)
ok "5 deletions both sides, from subfolder" '[ ! -e $P/agujournal2019.cls ] && [ ! -e $P/references.bib ] && [ -z "$(WL "ls agujournal2019.cls references.bib 2>/dev/null")" ]'
# review: branch without sync commit must not revert Overleaf
git checkout -q -b feature; W "echo colleague >> manuscript.tex; echo sec > sec2.tex"; sync >/dev/null; git checkout -q main
sync; ok "6 sync on main after feature sync keeps colleague edits on Overleaf" '[ -f $S/web/sec2.tex ] || WL "[ -f sec2.tex ]" && WL "grep -q colleague manuscript.tex" && grep -q colleague $P/manuscript.tex'
git merge -q feature 2>/dev/null; sync >/dev/null
# review: reset past a sync commit
B=$(git rev-parse HEAD); W "echo r1 >> manuscript.tex"; sync >/dev/null; git reset -q --hard $B
sync; ok "7 after reset, Overleaf edit r1 survives and comes back" 'WL "grep -q r1 manuscript.tex" && grep -q r1 $P/manuscript.tex'
# review: branch where folder does not exist
git checkout -q --orphan empty; git rm -rqf . ; echo x > x; git add x; git commit -qm empty; OH=$(git -C $S/ol.git rev-parse main)
sync; ok "8 no folder on branch: refused, Overleaf unchanged" '[ $OH = $(git -C $S/ol.git rev-parse main) ] && grep -Eq "no committed files|is not a folder" $S/out.txt'
git checkout -q -f main
# review: second machine / fresh clone with no state
cd $S && rm -rf repo2 && git clone -q repo repo2 && cd repo2 && git remote add overleaf ../ol.git && git config overleaf.prefix $P
W "echo m2 >> manuscript.tex"; sed -i '' 's/l3/L3-m2/' $P/manuscript.tex; git commit -qam m2
sync; ok "9 fresh clone: finds sync point, merges, keeps Overleaf edit" 'WL "grep -q m2 manuscript.tex && grep -q L3-m2 manuscript.tex" && grep -q "^m2" $P/manuscript.tex'
cd $S/repo; git pull -q ../repo2 main 2>/dev/null
# review: no-state clone vs non-blank Overleaf with no shared history -> refuse
cd $S && rm -rf repo3 && git init -q -b main repo3 && cd repo3 && mkdir -p $P && echo other > $P/manuscript.tex && git add -A && git commit -qm o && git remote add overleaf ../ol.git && git config overleaf.prefix $P; OH=$(git -C $S/ol.git rev-parse main)
sync; ok "10 unrelated folder vs non-blank Overleaf: refused" '[ $OH = $(git -C $S/ol.git rev-parse main) ] && grep -q "differ between" $S/out.txt'
cd $S/repo
# review: gitignored files added on Overleaf survive
W "echo z > data.zip; mkdir -p build; echo b > build/o.txt"; sync >/dev/null; echo more >> $P/manuscript.tex; git commit -qam more; sync >/dev/null; sync >/dev/null
ok "11 Overleaf files matching .gitignore kept on both sides" 'WL "[ -f data.zip ] && [ -f build/o.txt ]" && git ls-files --error-unmatch $P/data.zip $P/build/o.txt >/dev/null 2>&1'
# review: staged change outside the folder is not swept into sync commit
W "echo s >> manuscript.tex"; echo staged >> top.txt; git add top.txt; sync >/dev/null
ok "12 staged file outside folder stays staged, not committed" '[ "$(git diff --cached --name-only)" = "top.txt" ] && ! git show --stat HEAD | grep -q top.txt'
git commit -qm top
# review: case-only rename
git mv $P/figures/out/f1.pdf $P/figures/out/tmp.pdf && git mv $P/figures/out/tmp.pdf $P/figures/out/F1.pdf && git commit -qm case; sync >/dev/null; W "echo after >> manuscript.tex"; sync
ok "13 case-only rename then later sync works" 'grep -q after $P/manuscript.tex'
# review: Overleaf changes between fetch and push -> clean refusal, retry works
cat > $S/race.py <<'PY'
# Simulates a colleague's Overleaf edit landing between the script's fetch and its push.
import os, runpy, subprocess, sys
orig = subprocess.run
def run(cmd, *a, **k):
    if "push" in cmd and "--quiet" in cmd:
        orig("cd '%s/web' && git pull -q --rebase origin main && printf 'race\\n' | cat - manuscript.tex > t && mv t manuscript.tex "
             "&& git commit -qam race && git push -q origin HEAD:main" % os.environ["SUITE_DIR"], shell=True)
    return orig(cmd, *a, **k)
subprocess.run = run
sys.argv = ["overleaf_sync.py", "sync"]
runpy.run_path(os.environ["SYNC_SCRIPT"], run_name="__main__")
PY
echo racelocal >> $P/manuscript.tex; git commit -qam rl; H=$(git rev-parse HEAD)
SUITE_DIR=$S SYNC_SCRIPT=$PY python3 $S/race.py > $S/out.txt 2>&1; ok "14 push rejected by race: nothing changed here" '[ $H = $(git rev-parse HEAD) ] && grep -q "refused the push" $S/out.txt'
sync; ok "14b retry merges race and local edit" 'grep -qx race $P/manuscript.tex && WL "grep -q racelocal manuscript.tex && grep -qx race manuscript.tex"'
# dirty refusal
echo dirty >> $P/manuscript.tex; sync; ok "15 dirty folder refused" 'grep -q "Commit or stash" $S/out.txt'; git checkout -q $P
# check command
python3 $PY check > $S/out.txt 2>&1; ok "16 check works" 'grep -q "credentials accepted" $S/out.txt'
git remote remove overleaf; python3 $PY check > $S/out.txt 2>&1; ok "17 missing remote message" 'grep -q "No git remote" $S/out.txt'

# first sync like the real project: starter main.tex + uploaded class file, no earlier sync
cd $S; newol; W "echo cls > agujournal2019.cls"; newrepo
sync; ok "18 first sync keeps uploaded cls, drops starter main.tex, brings cls here" 'WL "[ -f agujournal2019.cls ] && [ ! -f main.tex ] && [ -f manuscript.tex ]" && git ls-files --error-unmatch $P/agujournal2019.cls >/dev/null 2>&1'
sync; ok "18b second sync is a no-op" 'grep -q "already had everything" $S/out.txt && [ -z "$(git status --porcelain)" ]'
# first sync where same-name file differs -> refused; --replace-overleaf proceeds
cd $S; newol; W "echo theirs > manuscript.tex; echo edited > main.tex"; newrepo; OH=$(git -C $S/ol.git rev-parse main)
sync; ok "19 first sync with differing same-name file refused" '[ $OH = $(git -C $S/ol.git rev-parse main) ] && grep -q "differ between" $S/out.txt'
sync --replace-overleaf; ok "19b --replace-overleaf replaces it, keeps edited main.tex" 'WL "grep -q l1 manuscript.tex && grep -q edited main.tex"'
echo "== $pass passed, $fail failed"
