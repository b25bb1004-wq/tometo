#!/usr/bin/env python3
"""quality-loop-kit installer (single file, standard library only, Python 3.9+).

  python3 install_quality_loop.py              install
  python3 install_quality_loop.py --dry-run    show what would change, write nothing
  python3 install_quality_loop.py --check      verify an installed copy
  python3 install_quality_loop.py --uninstall  remove it and restore settings.json and CLAUDE.md
  --force                                      replace a same-named skill you already have (a backup is kept)

It adds 4 skills, 1 agent, 2 hooks (UserPromptSubmit reminder, PreToolUse reminder) and a toolbelt, and edits
~/.claude/settings.json and ~/.claude/CLAUDE.md. Both edits are reversible: the originals are saved first.
"""
import base64
import hashlib
import json
import os
import shutil
import subprocess
import sys
import zlib

PAYLOAD = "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"  # base64(zlib(json {relative path: text}))
HOME = os.path.expanduser("~")
ROOT = os.path.join(HOME, ".claude")
KIT = os.path.join(ROOT, "quality-loop")
MANIFEST = os.path.join(KIT, "manifest.json")
SETTINGS = os.path.join(ROOT, "settings.json")
CLAUDE_MD = os.path.join(ROOT, "CLAUDE.md")
BEGIN, END = "<!-- quality-loop-kit:begin -->", "<!-- quality-loop-kit:end -->"
HOOKS = [("UserPromptSubmit", None, "python3 -I ~/.claude/quality-loop/hooks/quality_prompt.py", 5),
         ("PreToolUse", "Agent|Bash", "python3 -I ~/.claude/quality-loop/hooks/quality_guard.py", 5)]


def files():
    return json.loads(zlib.decompress(base64.b64decode(PAYLOAD)).decode())


def dest(rel):
    if rel.startswith(("skills/", "agents/")):
        return os.path.join(ROOT, rel)
    return os.path.join(KIT, rel)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def read(p):
    try:
        with open(p, "rb") as f:
            return f.read()
    except FileNotFoundError:
        return None


def write(p, data):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    tmp = p + ".tmp%d" % os.getpid()
    with open(tmp, "wb") as f:
        f.write(data)
    os.replace(tmp, p)


def load_manifest():
    try:
        return json.loads(read(MANIFEST) or b"")
    except ValueError:
        return None


def hook_entries(settings, add):
    """Add (or find) our hook commands. Returns the number of entries added."""
    hooks = settings.setdefault("hooks", {})
    n = 0
    for event, matcher, cmd, timeout in HOOKS:
        groups = hooks.setdefault(event, [])
        if any(h.get("command") == cmd for g in groups for h in g.get("hooks", [])):
            continue
        if add:
            g = {"hooks": [{"type": "command", "command": cmd, "timeout": timeout}]}
            if matcher:
                g["matcher"] = matcher
            groups.append(g)
        n += 1
    return n


def strip_hooks(settings):
    hooks = settings.get("hooks", {})
    for event in list(hooks):
        groups = []
        for g in hooks[event]:
            g["hooks"] = [h for h in g.get("hooks", []) if "quality-loop/hooks/" not in h.get("command", "")]
            if g["hooks"]:
                groups.append(g)
        if groups:
            hooks[event] = groups
        else:
            del hooks[event]
    if not hooks:
        settings.pop("hooks", None)


def install(dry, force):
    payload, man = files(), load_manifest() or {"files": {}}
    plan, skipped = [], []
    for rel, text in sorted(payload.items()):
        p, data = dest(rel), text.encode()
        cur = read(p)
        if cur == data:
            continue
        if cur is not None and man["files"].get(rel) != sha(cur) and not force:
            skipped.append(rel)  # a file of yours with the same name: never overwrite silently
            continue
        plan.append((rel, p, data, cur))
    raw = read(SETTINGS)
    try:
        settings = json.loads(raw.decode()) if raw and raw.strip() else {}
    except ValueError:
        sys.exit("settings.json is not valid JSON; fix it first. Nothing was changed.")
    added = hook_entries(settings, add=True)
    md = read(CLAUDE_MD)
    need_md = md is None or BEGIN.encode() not in md
    print(("DRY RUN, nothing written\n" if dry else "") + f"files to write: {len(plan)}; kept (yours): {skipped or 'none'}; "
          f"hooks to add: {added}; CLAUDE.md block: {'add' if need_md else 'present'}")
    for rel, p, _, cur in plan:
        print(("  replace " if cur is not None else "  add     ") + p.replace(HOME, "~"))
    if dry:
        return
    os.makedirs(os.path.join(KIT, "backup"), exist_ok=True)
    first = not os.path.exists(MANIFEST)
    if first:  # keep the originals once, so uninstall can restore them exactly
        for name, p in (("settings.json", SETTINGS), ("CLAUDE.md", CLAUDE_MD)):
            orig = read(p)
            write(os.path.join(KIT, "backup", name + (".orig" if orig is not None else ".absent")), orig or b"")
    for rel, p, data, cur in plan:
        if cur is not None:
            write(os.path.join(KIT, "backup", rel.replace("/", "__") + ".bak"), cur)
        write(p, data)
        if p.endswith(".py"):
            os.chmod(p, 0o755)
    if added:
        write(SETTINGS, (json.dumps(settings, indent=2, ensure_ascii=False) + "\n").encode())
    if need_md:
        block = (BEGIN + "\n" + payload["claude_md_block.md"].rstrip("\n") + "\n" + END + "\n").encode()
        sep = b"" if md is None or md.endswith(b"\n\n") or not md else (b"\n" if md.endswith(b"\n") else b"\n\n")
        write(CLAUDE_MD, (md or b"") + sep + block)
    man["files"] = {rel: sha(read(dest(rel)) or b"") for rel in payload if read(dest(rel)) == payload[rel].encode()}
    man["settings_sha"], man["claude_md_sha"] = sha(read(SETTINGS) or b""), sha(read(CLAUDE_MD) or b"")
    write(MANIFEST, json.dumps(man, indent=2).encode())
    print("installed. Start a new Claude Code session so the hooks load. Undo with --uninstall.")


def uninstall():
    man = load_manifest()
    if man is None:
        sys.exit("not installed (no manifest)")
    for rel, h in man["files"].items():
        p = dest(rel)
        cur = read(p)
        if cur is None:
            continue
        if sha(cur) != h:
            print("  kept (you edited it): " + p.replace(HOME, "~"))
            continue
        os.remove(p)
        d = os.path.dirname(p)
        if d != ROOT and not os.listdir(d) and d.startswith(ROOT):
            os.rmdir(d)
    for name, p, key in (("settings.json", SETTINGS, "settings_sha"), ("CLAUDE.md", CLAUDE_MD, "claude_md_sha")):
        cur, bdir = read(p), os.path.join(KIT, "backup")
        untouched = cur is not None and sha(cur) == man.get(key)
        if untouched:  # nothing changed it since we did: restore the original bytes
            orig = read(os.path.join(bdir, name + ".orig"))
            if orig is not None:
                write(p, orig)
            elif os.path.exists(os.path.join(bdir, name + ".absent")):
                os.remove(p)
        elif cur is not None and name == "settings.json":
            s = json.loads(cur.decode())
            strip_hooks(s)
            write(p, (json.dumps(s, indent=2, ensure_ascii=False) + "\n").encode())
        elif cur is not None:
            text = cur.decode()
            a, b = text.find(BEGIN), text.find(END)
            if a >= 0 and b > a:
                write(p, (text[:a].rstrip("\n") + "\n" + text[b + len(END):].lstrip("\n")).encode() if text[:a].strip() else text[b + len(END):].lstrip("\n").encode())
    shutil.rmtree(KIT, ignore_errors=True)
    print("uninstalled; settings.json and CLAUDE.md restored.")


def check():
    man = load_manifest()
    if man is None:
        sys.exit("not installed")
    bad = [rel for rel, h in man["files"].items() if sha(read(dest(rel)) or b"") != h]
    s = json.loads((read(SETTINGS) or b"{}").decode())
    cmds = [h.get("command") for g in sum(s.get("hooks", {}).values(), []) for h in g.get("hooks", [])]
    missing = [c for _, _, c, _ in HOOKS if c not in cmds]
    r = subprocess.run([sys.executable, "-I", os.path.join(KIT, "toolbelt.py"), "plan a release"], capture_output=True, text=True)
    print(f"files changed or missing: {bad or 'none'}; hooks missing: {missing or 'none'}; toolbelt exit {r.returncode}")
    sys.exit(1 if bad or missing or r.returncode else 0)


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--uninstall" in a:
        uninstall()
    elif "--check" in a:
        check()
    else:
        install("--dry-run" in a, "--force" in a)
