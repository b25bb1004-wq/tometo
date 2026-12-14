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
