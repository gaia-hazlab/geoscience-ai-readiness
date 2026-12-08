"""Rewrite SHA256SUMS.txt from tracked and new unignored files. Offline; run only after reviewing the changes."""
from pathlib import Path
import hashlib
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def main():
    listed = subprocess.check_output(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=ROOT).decode().split('\0')
    # .claude/ holds local agent tooling (preview configs, settings), never release files.
    files = sorted({p for p in listed if p and p != 'SHA256SUMS.txt' and not p.startswith('.claude/') and (ROOT / p).is_file()})
    # Files marked export-ignore in .gitattributes are not in the release archive, so they are not checksummed.
    attrs = subprocess.run(['git', 'check-attr', '--stdin', '-z', 'export-ignore'], cwd=ROOT, check=True,
                           input='\0'.join(files).encode(), capture_output=True).stdout.decode().split('\0')
    ignored = {attrs[i] for i in range(0, len(attrs) - 2, 3) if attrs[i + 2] == 'set'}
    files = [p for p in files if p not in ignored]
    lines = [f"{hashlib.sha256((ROOT / p).read_bytes()).hexdigest()}  {p}\n" for p in files]
    (ROOT / 'SHA256SUMS.txt').write_text(''.join(lines))
    print(f'Wrote {len(lines)} checksums.')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
