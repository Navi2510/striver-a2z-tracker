"""Tree helpers for dry.py files: build a tree from a level-order list and make tree cards."""
from collections import deque
from dryhelp import step, arr, tree, tstep

class Nd:
    def __init__(s, v): s.val = v; s.left = None; s.right = None

def build(a):
    if not a or a[0] is None: return None
    r = Nd(a[0]); r.i = 0; q = deque([r]); i = 1
    while q and i < len(a):
        n = q.popleft()
        if i < len(a) and a[i] is not None: n.left = Nd(a[i]); n.left.i = i; q.append(n.left)
        i += 1
        if i < len(a) and a[i] is not None: n.right = Nd(a[i]); n.right.i = i; q.append(n.right)
        i += 1
    return r

def card(V, hl=None, ok=(), dim=(), ptr=None, lab=None, pe=None, arrays=(), vars=None, check=None,
         en="", hi=None, title=None, final=False, extra=(), name=None, changed=None, by="val"):
    """One dry-run card: tree V (level-order, unique values) + optional arrays (stack / queue / output)."""
    hls = [hl] if hl is not None and not isinstance(hl, (list, tuple, set)) else list(hl or [])
    t = tree(V, name=name, hl=hls, ok=[x for x in ok if x not in hls], dim=list(dim), lab=lab, ptr=ptr, pe=pe, by=by)
    return tstep([t] + list(extra), arrays=list(arrays) or None, vars=vars, changed=changed, check=check, en=en, hi=hi, title=title, final=final)

def lst(vals, name, **kw):
    return arr(vals if vals else ["∅"], name, **kw)

def path_to(root, v):
    """values on the root→v path"""
    if root is None: return None
    if root.val == v: return [v]
    for c in (root.left, root.right):
        p = path_to(c, v)
        if p: return [root.val] + p
    return None

def rec_trav(V, order, final_name="answer"):
    """Recursive pre/in/post traversal, one card per event (call / add / return)."""
    root = build(V); out = []; stack = []; steps = []; seen = set()
    word = {"pre": "Root → Left → Right", "in": "Left → Root → Right", "post": "Left → Right → Root"}[order]
    def show(n, msg, en, hi, title):
        steps.append(card(V, hl=n.val if n else None, ok=list(out), ptr={"node": n.val} if n else None,
                          arrays=[lst([f"f({x})" for x in stack], "call stack", hl=[len(stack) - 1] if stack else None), lst(out, "output", ok=list(range(len(out))))],
                          check=msg, en=en, hi=hi, title=title))
    def add(n):
        out.append(n.val); show(n, f"add {n.val} → output", f"{word}: process {n.val} now.", f"{word}: abhi {n.val} process.", f"add {n.val}")
    def go(n):
        stack.append(n.val)
        show(n, f"call f({n.val})", f"Enter node {n.val}.", f"Node {n.val} me aaye.", f"enter {n.val}")
        if order == "pre": add(n)
        if n.left: go(n.left)
        if order == "in": add(n)
        if n.right: go(n.right)
        if order == "post": add(n)
        stack.pop()
    if root: go(root)
    steps.append(card(V, ok=list(out), arrays=[lst(out, "output", ok=list(range(len(out))))], vars={final_name: str(out)}, final=True,
                      en="Every node visited exactly once.", hi="Har node exactly ek baar."))
    return steps

def ser(r):
    """level-order list of the CURRENT structure (for trees that change shape)"""
    out = []; q = deque([r])
    while q:
        n = q.popleft()
        if n is None: out.append(None); continue
        out.append(n.val); q.append(n.left); q.append(n.right)
    while out and out[-1] is None: out.pop()
    return out

from dryhelp import graph, gstep, mstep

def gcard(G, hl=None, ok=(), dim=(), lab=None, ptr=None, pe=None, de=None, arrays=(), vars=None, check=None,
          en="", hi=None, title=None, final=False, changed=None, extra=()):
    """Graph card. G = dict(nodes=..., edges=..., directed=..., pos=...)."""
    hls = [hl] if hl is not None and not isinstance(hl, (list, tuple, set)) else list(hl or [])
    g = graph(G["nodes"], G["edges"], directed=G.get("directed", False), pos=G.get("pos"), name=G.get("name"),
              hl=hls, ok=[x for x in ok if x not in hls], dim=list(dim), lab=lab, ptr=ptr, pe=pe, de=de)
    return gstep([g] + list(extra), arrays=list(arrays) or None, vars=vars, check=check, en=en, hi=hi, title=title, final=final, changed=changed)

def grid(rows, hl=(), ok=(), dim=(), arrays=(), vars=None, check=None, en="", hi=None, title=None, final=False, changed=None, name=None):
    """Grid card (matrix). hl/ok/dim = lists of (r, c)."""
    s = mstep(rows, name=name, hl=list(hl), ok=list(ok), dim=list(dim), vars=vars, check=check, en=en, hi=hi, title=title, final=final, changed=changed)
    if arrays: s["arrays"] = list(arrays)
    return s
