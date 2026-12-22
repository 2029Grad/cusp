import json

problems = json.load(open("problems.json"))
try:
    content = json.load(open("content.json"))
except json.JSONDecodeError as e:
    raise SystemExit(f"content.json has a syntax error on line {e.lineno}: {e.msg}. Check for a missing comma or quote near there.")

ids = [p["id"] for p in problems]
fields = ("answer", "hint", "solution")
for f in fields:
    missing = [i for i in ids if not content.get(i, {}).get(f)]
    print(f"{len(ids) - len(missing)} of {len(ids)} have a {f}" + (f"  (missing: {', '.join(missing)})" if missing else ""))
for i in content:
    if i not in ids:
        print("WARNING: not in the problem set:", i)
for i, c in content.items():
    if c.get("answer") and c["answer"] not in "ABCDE":
        print("WARNING: answer must be A to E:", i, c["answer"])