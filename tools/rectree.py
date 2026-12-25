"""Recursion-tree dry runs: record calls/returns while simulating a recursive
function, then draw the whole call tree on every step (current call highlighted,
finished calls green, future calls faded, the active call path bold)."""
from dryhelp import graph, gstep

ZW = "\u200b"


def board(rows, name=None, hl=(), ok=()):
    m = {"vals": [list(map(str, r)) for r in rows]}
    if name: m["name"] = name
    if hl: m["hl"] = [list(x) for x in hl]
    if ok: m["ok"] = [list(x) for x in ok]
    return {"grid": m}


class RT:
    def __init__(self, name=None, spread=1.0):
        self.N, self.par, self.E = [], {}, []
        self.stack, self.done, self.lab, self.ev = [], set(), {}, []
        self.name, self.spread = name, spread

    # ---- recording ----
    def call(self, text, edge=None, lab=None):
        nid = str(text) + ZW * len(self.N)
        p = self.stack[-1] if self.stack else None
        self.N.append(nid); self.par[nid] = p
        if p is not None:
            self.E.append([p, nid, edge] if edge is not None else [p, nid])
        self.stack.append(nid)
        if lab is not None: self.lab[nid] = str(lab)
        return nid

    def ret(self, lab=None):
        nid = self.stack.pop(); self.done.add(nid)
        if lab is not None: self.lab[nid] = str(lab)
        return nid

    def label(self, lab, nid=None):
        self.lab[nid or self.stack[-1]] = str(lab)

    def snap(self, check, en="", hi=None, title=None, arrays=(), vars=None, final=False, changed=None, extra=(), cur="top"):
        c = (self.stack[-1] if self.stack else None) if cur == "top" else cur
        self.ev.append(dict(seen=len(self.N), cur=c, path=list(self.stack), done=set(self.done), lab=dict(self.lab),
                            check=check, en=en, hi=hi, title=title, arrays=list(arrays), vars=vars, final=final,
                            changed=changed, extra=list(extra)))

    # ---- drawing ----
    def steps(self, wide=None):
        kids = {n: [] for n in self.N}
        for n in self.N:
            if self.par[n] is not None: kids[self.par[n]].append(n)
        pos, x = {}, [0]

        def lay(n, d):
            if not kids[n]:
                pos[n] = (x[0] * self.spread, d); x[0] += 1; return
            for c in kids[n]: lay(c, d + 1)
            pos[n] = ((pos[kids[n][0]][0] + pos[kids[n][-1]][0]) / 2, d)

        for r in [n for n in self.N if self.par[n] is None]:
            lay(r, 0); x[0] += 0.5
        leaves = x[0]
        out = []
        for e in self.ev:
            seen = self.N[:e["seen"]]
            hl = [e["cur"]] if e["cur"] is not None and not e["final"] else []
            ok = [n for n in seen if n in e["done"] and n not in hl]
            dim = [n for n in self.N if n not in seen]
            g = graph(self.N, self.E, pos=pos, hl=hl, ok=ok, dim=dim,
                      lab={k: v for k, v in e["lab"].items() if k in seen},
                      pe=list(zip(e["path"], e["path"][1:])), de=[(a[0], a[1]) for a in self.E if a[1] not in seen], name=self.name)
            st = gstep([g] + e["extra"], arrays=e["arrays"] or None, vars=e["vars"], check=e["check"],
                       en=e["en"], hi=e["hi"], title=e["title"], final=e["final"], changed=e["changed"])
            if wide or (wide is None and leaves > 4): st["wide"] = True
            out.append(st)
        return out
