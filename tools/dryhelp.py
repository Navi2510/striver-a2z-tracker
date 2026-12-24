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

def mstep(grid, name=None, hl=None, ok=None, dim=None, **kw):
    """A card whose main picture is a matrix (list of rows). hl/ok/dim are lists of (r, c)."""
    s = step(**kw)
    m = {"vals": [list(r) for r in grid]}
    if name: m["name"] = name
    if hl: m["hl"] = [list(x) for x in hl]
    if ok: m["ok"] = [list(x) for x in ok]
    if dim: m["dim"] = [list(x) for x in dim]
    s["mat"] = m
    return s


def ll(vals, name="list", ptr=None, hl=None, ok=None, dim=None, link="s", cycle=None, end=None):
    """Linked list drawn as boxes with arrows. link='s' (singly, →) or 'd' (doubly, ⇄).
    cycle = index the tail points back to; end = text after the tail (default 'null')."""
    a = arr(vals, name, ptr, hl, ok, dim)
    a["link"] = link
    if cycle is not None and cycle >= 0: a["cycle"] = cycle
    if end: a["end"] = end
    return a


def tree(vals, name=None, hl=None, ok=None, dim=None, lab=None, ptr=None, pe=None, by="val", empty=None):
    """Binary tree from a level-order list (None = missing). hl/ok/dim/pe and keys of lab / values of ptr
    refer to node VALUES by default (by='val'); use by='idx' to give level-order indices instead."""
    vals = list(vals)
    def ix(x):
        if by == "idx": return x
        return vals.index(x)
    t = {"vals": vals}
    if name: t["name"] = name
    for k, v in (("hl", hl), ("ok", ok), ("dim", dim), ("pe", pe)):
        if v: t[k] = [ix(x) for x in v]
    if lab: t["lab"] = {str(ix(k)): v for k, v in lab.items()}
    if ptr: t["ptr"] = {k: ix(v) for k, v in ptr.items() if v is not None}
    if empty: t["empty"] = empty
    return t

def tstep(trees, **kw):
    """A card whose main picture is one or more trees (plus optional arrays / vars via step kwargs)."""
    s = step(**kw)
    s["trees"] = trees if isinstance(trees, list) else [trees]
    return s


def graph(nodes, edges, directed=False, pos=None, name=None, hl=None, ok=None, dim=None, lab=None, ptr=None, pe=None, de=None):
    """Graph picture. edges: (u, v) or (u, v, w). pos: {node: (x, y)} grid units. pe/de: edges to highlight / dim."""
    g = {"nodes": list(nodes), "edges": [list(e) for e in edges]}
    if directed: g["directed"] = True
    if pos: g["pos"] = {str(k): list(v) for k, v in pos.items()}
    if name: g["name"] = name
    for k, v in (("hl", hl), ("ok", ok), ("dim", dim)):
        if v: g[k] = [str(x) for x in v]
    if lab: g["lab"] = {str(k): v for k, v in lab.items()}
    if ptr: g["ptr"] = {k: str(v) for k, v in ptr.items() if v is not None}
    if pe: g["pe"] = [[str(a), str(b)] for a, b in pe]
    if de: g["de"] = [[str(a), str(b)] for a, b in de]
    return g

def gstep(graphs, **kw):
    s = step(**kw)
    s["trees"] = graphs if isinstance(graphs, list) else [graphs]
    return s
