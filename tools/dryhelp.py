"""Helpers for dry.py files: build dry-run steps from a real simulation."""
def step(vals=None, name="arr", ptr=None, hl=None, ok=None, dim=None, vars=None, changed=None,
         check=None, en="", hi=None, title=None, final=False, arrays=None):
    s = {}
    if title is not None: s["title"] = title
    if final: s["final"] = True
    if arrays is None and vals is not None:
        a = {"name": name, "vals": list(vals)}
        if ptr: a["ptr"] = dict(ptr)
        if hl: a["hl"] = list(hl)
        if ok: a["ok"] = list(ok)
        if dim: a["dim"] = list(dim)
        arrays = [a]
    if arrays: s["arrays"] = arrays
    if vars is not None: s["vars"] = dict(vars)
    if changed: s["changed"] = list(changed)
    if check: s["check"] = check
    if en: s["note"] = {"en": en, "hi": hi if hi is not None else en}
    return s
def arr(vals, name="arr", ptr=None, hl=None, ok=None, dim=None):
    a = {"name": name, "vals": list(vals)}
    if ptr: a["ptr"] = dict(ptr)
    if hl: a["hl"] = list(hl)
    if ok: a["ok"] = list(ok)
    if dim: a["dim"] = list(dim)
    return a

def rec(stack, out=None, outname="output", title=None, check=None, en="", hi=None, final=False, vars=None, changed=None, outok=None, extra=None):
    """A recursion card: the call stack (top highlighted) plus an output/array row."""
    arrays = [] if stack is None else [arr(stack if stack else ["∅"], "stack", hl=[len(stack) - 1] if stack else None)]
    if out is not None:
        arrays.append(arr(out if out else ["∅"], outname, ok=outok))
    if extra: arrays += extra
    return step(arrays=arrays or None, title=title, check=check, en=en, hi=hi, final=final, vars=vars, changed=changed)
