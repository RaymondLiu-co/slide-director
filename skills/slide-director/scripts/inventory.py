"""Local, read-only skill inventory. Only --remember writes the selected profile."""
import argparse
import json
import os
from pathlib import Path
import re
import shutil
import sys
import tempfile

PROFILES = ("light", "recommended", "full")
# Presence of these files is only a first check, never a promise of compatibility.
RESOURCES = {
    "frontend-slides": ("STYLE_PRESETS.md", "html-template.md", "viewport-base.css"),
    "guizang-ppt-skill": ("assets/template.html", "assets/template-swiss.html",
                          "references/presenter-mode.md", "scripts/validate-presenter-mode.mjs"),
    "deck-kit": ("00-agent-brief.md", "template/deck.html", "runtime/deck.js",
                 "runtime/deck.css", "export/deck.mjs", "export/package.json"),
    "huashu-design": ("references/modules/deck.md", "assets/deck_index.html",
                      "scripts/design_lint.py", "demos/"),
    "building-a-beatdeck": ("references/", "scripts/extract_pptx.py"),
    "create-slide": (),
    "slide-authoring": (),
}
RELEVANT = re.compile(
    r"幻灯|幻燈|演示|路演|演讲|简报|簡報|投影片|图表|折线图|slide|presentat|deck|ppt|"
    r"keynote|powerpoint|pitch[ -]book|huashu|\bcharts?\b", re.I)


def preference(value=None):
    folder = Path.home() / ".config" / "slide-director"
    target = folder / "profile"
    try:
        if target.is_symlink() or folder.is_symlink():
            return None, "请检查配置目录的链接，未读写偏好"
        if value is not None:
            folder.mkdir(mode=0o700, parents=True, exist_ok=True)
            with tempfile.NamedTemporaryFile(mode="w", encoding="ascii", dir=folder, delete=False) as f:
                f.write(value + "\n")
            try:
                os.replace(f.name, target)
            finally:
                if os.path.exists(f.name):
                    os.unlink(f.name)
        if not target.exists():
            return None, None
        if target.is_file() and target.stat().st_size <= 64:
            mode = target.read_text(encoding="ascii").strip()
            if mode in PROFILES:
                return mode, None
        return None, "偏好文件无效，请重新选择"
    except (OSError, UnicodeError):
        return None, "偏好读写失败，本次按对话选择执行"


def metadata(path):
    """Conservative subset of YAML. Unknown frontmatter stays unverified."""
    with path.open(encoding="utf-8-sig") as f:
        lines = f.read(12288).splitlines()
    if not lines or lines[0].strip() != "---" or "---" not in lines[1:]:
        return "", ""
    fields = {}
    key = ""
    for line in lines[1:lines.index("---", 1)]:
        if line.startswith((" ", "\t")) and key == "description":
            fields[key] += " " + line.strip()
        elif line and not line.startswith((" ", "\t", "#")):
            key, _, value = line.partition(":")
            if key in ("name", "description"):
                fields[key] = value.strip().strip("\"'")
    return fields.get("name", ""), fields.get("description", "").lstrip(">|-+ ")


def roots():
    home = Path.home()
    for root in (Path.cwd() / ".agents", Path.cwd() / ".claude",
                 home / ".agents", Path(os.getenv("CODEX_HOME") or home / ".codex"),
                 Path(os.getenv("CLAUDE_CONFIG_DIR") or home / ".claude")):
        yield root / "skills"


def missing(folder, name):
    result = []
    for part in RESOURCES.get(name, ()):
        item = folder / part
        if part.endswith("/"):
            ok = item.is_dir() and any(item.iterdir())
        else:
            ok = item.is_file() and item.stat().st_size > 0
        if not ok:
            result.append(part)
    return result


def discover():
    seen, entries, warnings = set(), [], []
    for root in dict.fromkeys(roots()):
        try:
            if not root.is_dir():
                continue
            children = sorted(root.iterdir())
        except OSError:
            warnings.append(str(root))
            continue
        for folder in children:
            if folder.name.startswith(".") or folder.name == "slide-director":
                continue
            path = folder / "SKILL.md"
            try:
                if path.is_symlink() or not path.is_file():
                    if path.is_symlink() or folder.name in RESOURCES or (folder.is_symlink() and not folder.exists()):
                        warnings.append(str(path))
                    continue
                real = path.resolve(strict=True)
                if real in seen:
                    continue
                seen.add(real)
                name, desc = metadata(path)
                slug = name.rsplit(":", 1)[-1]
                if slug in {"slide-director", "lark-drive", "lark-sheets"}:
                    continue
                summary = re.split(r"不负责|不适用|不負責|do not use for", desc, maxsplit=1, flags=re.I)[0]
                if slug not in RESOURCES and not RELEVANT.search(" ".join((folder.name, name, summary))):
                    continue
                if not name or not desc:
                    warnings.append(str(path))
                    continue
                item = {"name": name[:100], "path": str(path), "description": desc[:190]}
                if slug in RESOURCES:
                    item["missing"] = missing(folder, slug)
                entries.append(item)
            except (OSError, UnicodeError, RuntimeError):
                if folder.name in RESOURCES or RELEVANT.search(folder.name):
                    warnings.append(str(path))
    return entries, warnings


def has_file(path):
    try:
        return Path(path).is_file()
    except OSError:
        return False


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--remember", choices=PROFILES, help="只保存已选择的配置，不下载安装工具")
    args = parser.parse_args()
    profile, notice = preference(args.remember)
    entries, warnings = discover()
    tools = ("git", "node", "npm", "npx", "ffmpeg", "lark-cli", "google-chrome", "chromium")
    print(json.dumps({
        "profile": profile, "notice": notice, "candidates": entries,
        "inspect": warnings, "on_path": [k for k in tools if shutil.which(k)],
        "mac_browsers": [name for name in ("Google Chrome", "Microsoft Edge", "Chromium")
                         if sys.platform == "darwin" and any(
                             has_file(root / (name + ".app") / "Contents/MacOS" / name)
                             for root in (Path("/Applications"), Path.home() / "Applications"))],
        "open_slide_workspace": has_file("open-slide.config.ts"),
        "open_slide_core": has_file("node_modules/@open-slide/core/package.json"),
        "beatdeck_workspace": has_file("deck/deck.config.ts") and has_file("skills/building-a-beatdeck/SKILL.md"),
    }, ensure_ascii=False, indent=2))
    return int(bool(args.remember and notice))


if __name__ == "__main__":
    sys.exit(main())
