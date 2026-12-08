#!/usr/bin/env python3
"""Keep one folder of a git repository and an Overleaf project in step through Overleaf's git remote.

    overleaf_sync.py configure --project <id or URL> --prefix <folder>   # once per repository
    overleaf_sync.py check                                             # read only
    overleaf_sync.py sync                                              # merge, push to Overleaf, commit here

configure adds the remote, sets the git user name Overleaf expects ("git") and records the folder
in git config (overleaf.prefix). It never asks for or stores the token: git asks the first time it
talks to Overleaf; give the Overleaf git token (starts with olp_). On macOS, store it with
`git config --global credential.helper osxkeychain`.

The 'overleaf' remote is for this script only. Never run `git push overleaf` or `git pull overleaf`
in this repository: its history is unrelated to Overleaf's, so Overleaf rejects the push
("forced push prohibited") and git refuses the pull ("unrelated histories").

How sync works. A private clone of the Overleaf project lives in .git/overleaf/<remote>/clone.
The sync point is the newest Overleaf commit whose files equal this folder at some commit in the
history of HEAD; it is found from history, so a branch switch, a reset, a second computer or a
fresh clone cannot make the script mistake old files for new edits. From the sync point, git
applies this folder's committed files, merges Overleaf's current head (a three-way merge: edits
on both sides are combined; the same lines changed on both sides stop the sync with nothing
changed), pushes the result to Overleaf as an ordinary push, and commits it here. Overleaf
refuses force pushes. With no earlier sync, the first sync keeps files that exist only on Overleaf
(such as an uploaded class file), drops Overleaf's untouched starter main.tex, and refuses if a
file exists on both sides with different content, unless --replace-overleaf is given.
"""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from urllib.parse import urlsplit, urlunsplit

if sys.version_info < (3, 9):
    sys.exit("Python 3.9 or later is required.")

PREFIX = None   # set in main() from --prefix or git config overleaf.prefix
# Abort an HTTP transfer that stays below 1 kB/s for 60 s instead of hanging; no effect on local commands.
NET = ["-c", "http.lowSpeedLimit=1000", "-c", "http.lowSpeedTime=60"]


def run_git(*args, cwd, check=True, stdin=None):
    r = subprocess.run(["git", *NET, *args], cwd=cwd, capture_output=True, text=True, input=stdin)
    if check and r.returncode != 0:
        sys.stderr.write(r.stderr or r.stdout)
        raise SystemExit(f"git {args[0] if args[0] != '-c' else args[2]} failed (exit {r.returncode}).")
    return r


ROOT = Path(run_git("rev-parse", "--show-toplevel", cwd=Path.cwd()).stdout.strip())
# Shared by all worktrees of this repository.
COMMON_DIR = (ROOT / run_git("rev-parse", "--git-common-dir", cwd=ROOT).stdout.strip()).resolve()


def git(*args, cwd=ROOT, stdin=None):
    return run_git(*args, cwd=cwd, stdin=stdin).stdout


def say(msg):
    print(msg, flush=True)


def masked(url):
    p = urlsplit(url)
    if p.password:
        p = p._replace(netloc=f"{p.username}:***@{p.hostname}" + (f":{p.port}" if p.port else ""))
    return urlunsplit(p)


def remote_url(remote):
    r = run_git("remote", "get-url", remote, cwd=ROOT, check=False)
    if r.returncode != 0:
        raise SystemExit(f"No git remote '{remote}'. Add it: git remote add {remote} https://git.overleaf.com/<project id>")
    url = r.stdout.strip()
    if "://" not in url and ":" not in url.split("/")[0] and not os.path.isabs(url):
        url = str((ROOT / url).resolve())          # a local path, used from inside the private clone
    return url


def cred_args():
    """This repository's credential.* settings, passed to git commands run in the private clone."""
    out = run_git("config", "--local", "-z", "--get-regexp", r"^credential\.", cwd=ROOT, check=False).stdout
    return [a for kv in out.split("\0") if kv for a in ("-c", "=".join(kv.split("\n", 1)))]


def remote_branch(remote):
    """Overleaf's branch: 'master' on older projects, 'main' on newer ones."""
    url = remote_url(remote)
    r = run_git("ls-remote", "--symref", remote, "HEAD", cwd=ROOT, check=False)
    if r.returncode != 0:
        sys.stderr.write(r.stderr)
        raise SystemExit(f"Cannot reach Overleaf at {masked(url)}. Check the project id. On an authentication "
                         "error the password must be an Overleaf git token (olp_...) from the account that owns the project.")
    for line in r.stdout.splitlines():
        if line.startswith("ref:"):
            return line.split()[1].removeprefix("refs/heads/")
    return "master"


def state_dir(remote):
    return COMMON_DIR / "overleaf" / remote


def rel(paths):
    return {p[len(PREFIX) + 1:] for p in paths if p.startswith(PREFIX + "/")}


def tracked_files():
    return rel(p for p in git("ls-files", "-z", "--", PREFIX).split("\0") if p)


def clone_files(clone):
    return {p for p in git("ls-files", "-z", cwd=clone).split("\0") if p}


def fingerprint(listing):
    """Files and contents of a tree listing (`ls-tree -r -z`), ignoring file modes."""
    entries = []
    for e in listing.split("\0"):
        if e:
            meta, path = e.split("\t", 1)
            entries.append((path, meta.split()[2]))
    return tuple(sorted(entries))


def folder_fingerprints(limit=500):
    """Fingerprints of this folder at HEAD and at the commits in HEAD's history that changed it."""
    commits = ["HEAD"] + git("log", "--full-history", f"--max-count={limit}", "--format=%H", "HEAD", "--", PREFIX).split()
    fps = set()
    for c in commits:
        r = run_git("ls-tree", "-r", "-z", f"{c}:{PREFIX}", cwd=ROOT, check=False)
        if r.returncode == 0 and r.stdout:
            fps.add(fingerprint(r.stdout))
    return fps


def find_sync_point(clone, branch, remote, limit=3000):
    """Newest Overleaf commit whose files equal this folder at some commit reachable from HEAD."""
    fps = folder_fingerprints()
    recorded = state_dir(remote) / "last_synced"
    candidates = []
    if recorded.exists():
        candidates.append(recorded.read_text().split()[0])
    candidates += git("rev-list", f"--max-count={limit}", f"origin/{branch}", cwd=clone).split()
    for c in candidates:
        r = run_git("ls-tree", "-r", "-z", c, cwd=clone, check=False)
        if r.returncode == 0 and fingerprint(r.stdout) in fps:
            if run_git("merge-base", "--is-ancestor", c, f"origin/{branch}", cwd=clone, check=False).returncode == 0:
                return c
    return None


def first_sync_plan(clone, branch, ours, src):
    """With no earlier sync: (Overleaf files to drop, files on both sides that differ)."""
    head = f"origin/{branch}"
    theirs_files = set(git("ls-tree", "-r", "-z", "--name-only", head, cwd=clone).split("\0")) - {""}
    root = git("rev-list", "--max-parents=0", head, cwd=clone).split()[0]
    drop = set()
    if "main.tex" in theirs_files - ours and run_git("diff", "--quiet", root, head, "--", "main.tex",
                                                     cwd=clone, check=False).returncode == 0:
        drop.add("main.tex")     # Overleaf's untouched starter file
    differ = {n for n in theirs_files & ours if _blob(clone, f"{head}:{n}") != _blob_file(src / n)}
    return drop, differ


def _blob(cwd, spec):
    return git("rev-parse", spec, cwd=cwd).strip()


def _blob_file(path):
    return git("hash-object", "--", str(path)).strip()


def copy_files(src, dst, names, delete):
    """Make dst hold src's version of `names` (contents and mode) and drop `delete`. Return files changed."""
    changed = 0
    for name in sorted(delete):
        (dst / name).unlink()
        changed += 1
        parent = (dst / name).parent
        while parent != dst and parent.is_dir() and not any(parent.iterdir()):
            parent.rmdir()
            parent = parent.parent
    for name in sorted(names):
        s, d = src / name, dst / name
        if d.is_file() and d.read_bytes() == s.read_bytes():
            continue
        d.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(s, d)
        shutil.copymode(s, d)
        changed += 1
    return changed


def stage(cwd, prefix, present, removed):
    """Stage exactly `present` (forced past .gitignore) and the removal of `removed`."""
    def full(n):
        return f"{prefix}/{n}" if prefix else n
    if removed:   # explicit, so a case-only rename is seen on a case-insensitive disk
        git("rm", "--cached", "--quiet", "--ignore-unmatch", "--pathspec-from-file=-", "--pathspec-file-nul",
            cwd=cwd, stdin="\0".join(full(n) for n in removed))
    if present:
        git("add", "--force", "--pathspec-from-file=-", "--pathspec-file-nul",
            cwd=cwd, stdin="\0".join(full(n) for n in present))


def cmd_check(remote):
    say(f"remote     {remote} -> {masked(remote_url(remote))}")
    user = run_git("config", "--get", "credential.https://git.overleaf.com.username", cwd=ROOT, check=False).stdout.strip()
    if "@" not in urlsplit(remote_url(remote)).netloc:
        say(f"username   {user or 'not set: git config credential.https://git.overleaf.com.username git'}")
    branch = remote_branch(remote)
    head = git("ls-remote", remote, f"refs/heads/{branch}").split()[0]
    say(f"branch     {branch}; credentials accepted; Overleaf head {head[:12]}")
    say(f"folder     {len(tracked_files())} committed files in {PREFIX}")
    for cls in document_classes(ROOT / PREFIX):
        here = (ROOT / PREFIX / f"{cls}.cls").exists()
        tex = shutil.which("kpsewhich") and subprocess.run(["kpsewhich", f"{cls}.cls"], capture_output=True, text=True).stdout.strip()
        where = "in the folder" if here else ("in the local TeX installation" if tex else
                                              "missing: upload it on Overleaf (or commit it here), then sync")
        say(f"class      {cls}.cls {where}")


def document_classes(folder):
    """Classes named by \\documentclass in the folder's .tex files."""
    import re
    found = []
    for t in sorted(folder.glob("*.tex")):
        m = re.search(r"^\s*\\documentclass(?:\[[^]]*\])?\{([^}]+)\}", t.read_text(errors="ignore"), re.M)
        if m and m.group(1) not in found:
            found.append(m.group(1))
    return found


def cmd_sync(remote, replace_overleaf):
    ours = tracked_files()
    if not ours:
        raise SystemExit(f"{PREFIX} has no committed files on this branch. Check out the branch that holds the paper.")
    dirty = git("status", "--porcelain", "--", PREFIX)
    if dirty.strip():
        sys.stderr.write(dirty)
        raise SystemExit(f"Commit or stash the changes in {PREFIX} first; sync uses committed files only.")
    branch = remote_branch(remote)
    url = remote_url(remote)
    clone = state_dir(remote) / "clone"
    if not (clone / ".git").exists():
        clone.parent.mkdir(parents=True, exist_ok=True)
        git(*cred_args(), "clone", "--quiet", "--no-checkout", url, str(clone))
    git("remote", "set-url", "origin", url, cwd=clone)
    git(*cred_args(), "fetch", "--quiet", "--prune", "origin", cwd=clone)
    for key, fallback in (("user.name", "overleaf-sync"), ("user.email", "overleaf-sync@localhost")):
        value = run_git("config", "--get", key, cwd=ROOT, check=False).stdout.strip()
        git("config", key, value or fallback, cwd=clone)
    theirs = git("rev-parse", f"origin/{branch}", cwd=clone).strip()

    base = find_sync_point(clone, branch, remote)
    keep_theirs = set()
    if base is None:
        drop, differ = first_sync_plan(clone, branch, ours, ROOT / PREFIX)
        if differ and not replace_overleaf:
            raise SystemExit("No earlier sync with this branch was found, and these files differ between this folder and\n"
                             "Overleaf: " + ", ".join(sorted(differ)) + ".\nSyncing would overwrite Overleaf's versions. "
                             "Check out the branch that was synced before, or rerun\nwith --replace-overleaf if "
                             "Overleaf's versions of those files hold nothing to keep.")
        theirs_files = set(git("ls-tree", "-r", "-z", "--name-only", f"origin/{branch}", cwd=clone).split("\0")) - {""}
        keep_theirs = theirs_files - ours - drop
        say("First sync." + (" Removing Overleaf's starter main.tex." if drop else "")
            + (f" Keeping Overleaf's {', '.join(sorted(keep_theirs))} and bringing it here." if keep_theirs else "")
            + (f" Replacing Overleaf's {', '.join(sorted(differ))} with this folder's version." if differ else ""))
        base = theirs

    run_git("merge", "--abort", cwd=clone, check=False)
    git("checkout", "--quiet", "--force", "-B", "github", base, cwd=clone)
    git("clean", "--quiet", "-fdx", cwd=clone)

    # 1. This folder's committed files on top of the sync point.
    here = git("rev-parse", "--short", "HEAD").strip()
    gone = clone_files(clone) - ours - keep_theirs
    if copy_files(ROOT / PREFIX, clone, ours, gone):
        stage(clone, "", ours, gone)
        git("commit", "--quiet", "-m", f"GitHub {here}", cwd=clone)

    # 2. Overleaf's edits since the sync point, merged in.
    if theirs != base:
        m = run_git("merge", "--no-edit", "-m", f"Merge Overleaf {theirs[:12]} with GitHub {here}",
                    f"origin/{branch}", cwd=clone, check=False)
        if m.returncode != 0:
            conflicts = git("diff", "--name-only", "--diff-filter=U", cwd=clone).split()
            run_git("merge", "--abort", cwd=clone, check=False)
            raise SystemExit("The same lines changed on both sides in: " + ", ".join(conflicts or ["(see git output above)"])
                             + ".\nNothing was changed here or on Overleaf. Make the two versions agree (edit here or on\n"
                             "Overleaf), commit, and sync again.")

    # 3. Push to Overleaf first: a fast-forward, because the result contains Overleaf's head.
    new = git("rev-parse", "HEAD", cwd=clone).strip()
    if new != theirs:
        p = run_git(*cred_args(), "push", "--quiet", "origin", f"HEAD:refs/heads/{branch}", cwd=clone, check=False)
        if p.returncode != 0:
            sys.stderr.write(p.stderr)
            raise SystemExit("Overleaf refused the push, usually because someone edited it while this ran. Nothing was\n"
                             "changed here or on Overleaf. Run sync again. Do not push by hand, force-push or reclone.")
        say(f"Pushed to Overleaf ({branch} now {new[:12]}).")
    else:
        say("Overleaf already had everything from this folder.")

    # 4. The merged result back into this folder, committed here (folder only).
    merged = clone_files(clone)
    if copy_files(clone, ROOT / PREFIX, merged, ours - merged):
        stage(ROOT, PREFIX, merged, ours - merged)
        git("commit", "--quiet", "-m", f"Sync {PREFIX} with Overleaf {new[:12]}", "--", PREFIX)
        say(f"Brought Overleaf's edits into {PREFIX}: {git('log', '-1', '--oneline').strip()}")
    (state_dir(remote) / "last_synced").write_text(new + "\n")


def cmd_configure(remote, project, prefix):
    if not project or not prefix:
        raise SystemExit("configure needs --project <Overleaf project id or URL> and --prefix <folder>.")
    pid = project.rstrip("/").split("/")[-1]
    if not pid.isalnum():
        raise SystemExit(f"'{project}' does not look like an Overleaf project id or URL.")
    url = f"https://git.overleaf.com/{pid}"
    folder = (ROOT / prefix).resolve()
    if not folder.is_dir() or ROOT not in folder.parents:
        raise SystemExit(f"{prefix} is not a folder inside {ROOT}.")
    rel_prefix = folder.relative_to(ROOT).as_posix()
    if run_git("remote", "get-url", remote, cwd=ROOT, check=False).returncode == 0:
        git("remote", "set-url", remote, url)
    else:
        git("remote", "add", remote, url)
    git("config", "credential.https://git.overleaf.com.username", "git")
    git("config", "overleaf.prefix", rel_prefix)
    say(f"remote {remote} -> {url}; folder {rel_prefix}. Next: overleaf_sync.py check (git asks for the olp_ token once).")


def main():
    global PREFIX
    ap = argparse.ArgumentParser(description="Sync one folder of this repository with an Overleaf project.")
    ap.add_argument("command", choices=["configure", "check", "sync"])
    ap.add_argument("--remote", default=os.environ.get("OVERLEAF_REMOTE", "overleaf"))
    ap.add_argument("--prefix", help="folder synced with Overleaf (default: git config overleaf.prefix)")
    ap.add_argument("--project", help="configure: Overleaf project id or URL")
    ap.add_argument("--replace-overleaf", action="store_true",
                    help="allow the first sync to replace files that differ on a non-blank Overleaf project")
    a = ap.parse_args()
    if a.command == "configure":
        return cmd_configure(a.remote, a.project, a.prefix)
    PREFIX = (a.prefix or run_git("config", "--get", "overleaf.prefix", cwd=ROOT, check=False).stdout.strip()).strip("/")
    if not PREFIX:
        raise SystemExit("No folder set. Run: overleaf_sync.py configure --project <id> --prefix <folder>, or pass --prefix.")
    if not (ROOT / PREFIX).is_dir():
        raise SystemExit(f"{PREFIX} is not a folder in {ROOT}.")
    if a.command == "check":
        cmd_check(a.remote)
    else:
        cmd_sync(a.remote, a.replace_overleaf)


if __name__ == "__main__":
    main()
