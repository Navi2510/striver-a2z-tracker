from dryhelp import step
S = list("  hello   world  "); n = len(S)
o = []; i = n - 1; ans = ""
while i >= 0:
    a = i
    while i >= 0 and S[i] == ' ': i -= 1
    if i < 0:
        o.append(step(S, name="s", dim=list(range(0, a + 1)), vars={"ans": ans}, check="only spaces left → stop", en="Done scanning.", hi="Scan khatam.", title="end")); break
    end = i
    while i >= 0 and S[i] != ' ': i -= 1
    w = "".join(S[i + 1:end + 1]); ans = (ans + " " if ans else "") + w
    o.append(step(S, name="s", ptr={"i": max(i, 0), "end": end}, ok=list(range(i + 1, end + 1)), dim=list(range(end + 1, a + 1)), vars={"word": w, "ans": ans}, changed=["ans"], check=f"skip spaces, word = s[{i+1}..{end}] = \"{w}\"", en="Copy the word found from the right.", hi="Right se mila word copy.", title=f"word ending at {end}"))
o.append(step(S, name="s", vars={"answer": ans}, final=True, en="world hello.", hi="world hello."))
b = [step(S, name="s", ok=[2, 3, 4, 5, 6], check="word 1 = hello", en="Collect words left to right.", hi="Words left se right jodo.", title="collect"),
     step(S, name="s", ok=[10, 11, 12, 13, 14], vars={"words": "[hello, world]"}, check="word 2 = world", en="List complete.", hi="List poori.", title="collect"),
     step(S, name="s", vars={"answer": "world hello"}, final=True, en="Join from the end.", hi="End se join.")]
I = 's = "  hello   world  "'
DRY = {"brute": {"input": I, "steps": b}, "optimal": {"input": I, "steps": o}}
