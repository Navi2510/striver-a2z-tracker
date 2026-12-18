from dryhelp import step, arr
a = [1, 2, 2, 3, 5]; b = [2, 2, 4, 5]; n, m = len(a), len(b); D = {}
inp = "a = [1, 2, 2, 3, 5], b = [2, 2, 4, 5]"
# union brute
st = []; S = []
for name, src in (("a", a), ("b", b)):
    for k, x in enumerate(src):
        new = x not in S
        if new: S = sorted(S + [x])
        st.append(step(arrays=[arr(src, name, ptr={"k": k}, hl=[k]), arr(S, "set", ok=[S.index(x)] if new else None)], check=f"add {x} → " + ("new ✅" if new else "already there ❌"),
                       en=(f"{x} added (set stays sorted)." if new else f"{x} already in set."), hi=(f"{x} add hua (set sorted rehta hai)." if new else f"{x} pehle se set me hai."), title=f"insert {name}[{k}]"))
st.append(step(S, name="union", ok=list(range(len(S))), final=True, en=f"Union = {S}.", hi=f"Union = {S}."))
D["unionBrute"] = {"input": inp, "steps": st}
# union optimal
st = []; res = []; i = j = 0
def add(x):
    if not res or res[-1] != x:
        res.append(x); return True
    return False
def snap(chk, en, hi, title, hla=None, hlb=None, pi=None, pj=None):
    st.append(step(arrays=[arr(a, "a", ptr={"i": pi} if pi is not None and pi < n else None, hl=hla), arr(b, "b", ptr={"j": pj} if pj is not None and pj < m else None, hl=hlb), arr(res if res else ["∅"], "res", ok=[len(res)-1] if res else None)], check=chk, en=en, hi=hi, title=title))
while i < n and j < m:
    pi, pj = i, j
    if a[i] <= b[j]:
        x = a[i]; ok = add(x); chk = f"a[{i}]={x} <= b[{j}]={b[j]} → take a · " + ("new ✅" if ok else "dup ❌")
        hla, hlb = [i], None; i += 1
    else:
        x = b[j]; ok = add(x); chk = f"a[{i}]={a[i]} > b[{j}]={x} → take b · " + ("new ✅" if ok else "dup ❌")
        hla, hlb = None, [j]; j += 1
    snap(chk, (f"Add {x}." if ok else f"{x} equals res's last → skip."), (f"{x} add karo." if ok else f"{x} res ke last ke barabar → skip."), ("take a" if hla else "take b"), hla, hlb, pi, pj)
while i < n:
    x = a[i]; ok = add(x); i += 1
    snap(f"leftover a: {x} " + ("✅" if ok else "dup ❌"), f"b is finished, pour in a's {x}.", f"b khatam, a ka {x} daalo.", "leftover a", [i-1], None, i-1, None)
while j < m:
    x = b[j]; ok = add(x); j += 1
    snap(f"leftover b: {x} " + ("new ✅" if ok else "dup ❌"), (f"a is finished, add b's {x}." if ok else f"a is finished; {x} is a duplicate → skip."), (f"a khatam, b ka {x} add karo." if ok else f"a khatam; {x} duplicate hai → skip."), "leftover b", None, [j-1], None, j-1)
st.append(step(res, name="union", ok=list(range(len(res))), final=True, en=f"Union = {res}.", hi=f"Union = {res}."))
D["unionOptimal"] = {"input": inp, "steps": st}
# intersection brute
st = []; vis = [0]*m; res = []
for i in range(n):
    for j in range(m):
        if a[i] == b[j] and not vis[j]:
            vis[j] = 1; res.append(a[i])
            st.append(step(arrays=[arr(a, "a", ptr={"i": i}, hl=[i]), arr(b, "b", ptr={"j": j}, hl=[j]), arr(vis, "vis", ok=[k for k in range(m) if vis[k]]), arr(res, "res")], check=f"a[{i}]={a[i]} == b[{j}] && !vis[{j}] ✅",
                           en=f"Match → add {a[i]}, mark vis[{j}].", hi=f"Match → {a[i]} add, vis[{j}] mark.", title=f"i = {i}, j = {j}"))
            break
        if b[j] > a[i]:
            st.append(step(arrays=[arr(a, "a", ptr={"i": i}, hl=[i]), arr(b, "b", ptr={"j": j}, hl=[j]), arr(vis, "vis", ok=[k for k in range(m) if vis[k]]), arr(res if res else ["∅"], "res")], check=f"b[{j}]={b[j]} > a[{i}]={a[i]} → stop",
                           en=f"b is sorted, nothing equal to {a[i]} further right.", hi=f"b sorted hai, aage {a[i]} ke barabar kuch nahi.", title=f"i = {i}, j = {j}"))
            break
        if a[i] == b[j]:
            st.append(step(arrays=[arr(a, "a", ptr={"i": i}, hl=[i]), arr(b, "b", ptr={"j": j}, hl=[j]), arr(vis, "vis", ok=[k for k in range(m) if vis[k]]), arr(res if res else ["∅"], "res")], check=f"a[{i}]={a[i]} == b[{j}] but vis[{j}]=1 ❌",
                           en=f"b[{j}] already used, keep looking.", hi=f"b[{j}] pehle hi use ho chuka, aage dekho.", title=f"i = {i}, j = {j}"))
st.append(step(res, name="res", ok=list(range(len(res))), final=True, en=f"Intersection = {res}.", hi=f"Intersection = {res}."))
D["interBrute"] = {"input": inp, "steps": st}
# intersection optimal
st = []; res = []; i = j = 0
while i < n and j < m:
    if a[i] < b[j]:
        chk = f"a[{i}]={a[i]} < b[{j}]={b[j]} → i++"; en, hi = f"{a[i]} can't match anything left in b.", f"{a[i]} ka b me koi match nahi bacha."; hla, hlb = [i], None; ni, nj = i+1, j
    elif b[j] < a[i]:
        chk = f"b[{j}]={b[j]} < a[{i}]={a[i]} → j++"; en, hi = f"{b[j]} can't match anything left in a.", f"{b[j]} ka a me koi match nahi bacha."; hla, hlb = None, [j]; ni, nj = i, j+1
    else:
        res.append(a[i]); chk = f"a[{i}] == b[{j}] = {a[i]} ✅"; en, hi = f"Common → add {a[i]}, move both.", f"Common → {a[i]} add, dono aage."; hla, hlb = [i], [j]; ni, nj = i+1, j+1
    st.append(step(arrays=[arr(a, "a", ptr={"i": i}, hl=hla), arr(b, "b", ptr={"j": j}, hl=hlb), arr(res if res else ["∅"], "res", ok=[len(res)-1] if res and hla and hlb else None)], check=chk, en=en, hi=hi, title=f"i = {i}, j = {j}"))
    i, j = ni, nj
st.append(step(res, name="res", ok=list(range(len(res))), final=True, en=f"One array finished. Intersection = {res}.", hi=f"Ek array khatam. Intersection = {res}."))
D["interOptimal"] = {"input": inp, "steps": st}
DRY = D
