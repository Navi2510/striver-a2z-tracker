#!/usr/bin/env python3
"""Build articles/*.json from article-src/<question-id>/.

Question folder: article.json (text as {"en","hi"} pairs) + <approach-key>.java/.cpp
per approach. Topic folder: article.json with "type":"topic" and sections; a
section with "codeKey" pulls <codeKey>.java/.cpp.
Optional dry.py in a folder: defines DRY = {approach-or-codeKey: {...dry run...}},
so dry runs come from a real simulation instead of being typed by hand.
Run from the repo root:  python3 tools/build_articles.py
"""
import json, pathlib, runpy, sys
sys.path.insert(0, str(pathlib.Path(__file__).parent))
from hinglish import walk as hinglish_walk
root = pathlib.Path(__file__).resolve().parent.parent
src, out = root / "article-src", root / "articles"
sys.path.insert(0, str(root / "tools"))
out.mkdir(exist_ok=True)

def code_for(d, key, need_java=True):
    c = {}
    for lang in ("java", "cpp"):
        f = d / f"{key}.{lang}"
        if f.exists():
            c[lang] = f.read_text(encoding="utf-8").strip("\n")
    if need_java and "java" not in c:
        raise SystemExit(f"{d.name}: missing {key}.java")
    return c

ids, titles = [], {}
for d in sorted((p for p in src.iterdir() if p.is_dir()), key=lambda p: [int(x) if x.isdigit() else x for x in __import__("re").split(r"(\d+)", p.name)]):
    if not (d / "article.json").exists():
        print(f"skip {d.name}: no article.json yet")
        continue
    a = json.loads((d / "article.json").read_text(encoding="utf-8"))
    a["id"] = d.name
    dry = runpy.run_path(str(d / "dry.py"))["DRY"] if (d / "dry.py").exists() else {}
    items = a["sections"] if a.get("type") == "topic" else a["approaches"]
    for it in items:
        key = it.get("codeKey") if a.get("type") == "topic" else it["key"]
        if key:
            it["code"] = code_for(d, key)
            if key in dry and "dry" not in it:
                it["dry"] = dry[key]
    hinglish_walk(a)                                   # natural spoken Hinglish
    (out / f"{d.name}.json").write_text(json.dumps(a, ensure_ascii=False, separators=(",", ":")), encoding="utf-8")
    ids.append(d.name); titles[d.name] = a["title"]
(out / "index.json").write_text(json.dumps({"ids": ids, "titles": titles}, ensure_ascii=False, indent=1), encoding="utf-8")
print(f"built {len(ids)} articles")
