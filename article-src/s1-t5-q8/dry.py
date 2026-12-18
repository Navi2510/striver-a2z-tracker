from dryhelp import rec, arr, step
t = list("aba"); s = [step(list("Ab,a"), name="s", en="Keep letters/digits, lowercase.", hi="Letters/digits rakho, lowercase.", title="clean"),
                       step(t, name="t", ok=[0, 1, 2], check='t = "aba"', en="Cleaned string.", hi="Saaf string.", title="cleaned")]
st = ["check(0)"]
s.append(rec(st, extra=[arr(t, "t", ptr={"i": 0, "n-i-1": 2}, hl=[0, 2])], check="t[0]='a' == t[2]='a' ✅", en="Match, go inside.", hi="Match, andar chalo.", title="check(0)"))
st.append("check(1)")
s.append(rec(st, extra=[arr(t, "t", ptr={"i": 1})], check="1 >= 3/2 = 1 ✅ return true", en="Reached the middle.", hi="Middle aa gaya.", title="check(1)"))
s.append(step(t, name="t", ok=[0, 1, 2], vars={"answer": "true"}, final=True, en="true bubbles up.", hi="true upar aata hai."))
src = list("Ab,a"); o = [step(src, name="s", ptr={"l": 0, "r": 3}, hl=[0, 3], check="'a' == 'a' ✅", en="Both alphanumeric, equal ignoring case.", hi="Dono alphanumeric, case ignore karke barabar.", title="l=0, r=3"),
                          step(src, name="s", ptr={"l": 1, "r": 2}, hl=[2], check="s[2]=',' not alnum → r--", en="Skip the comma.", hi="Comma skip.", title="skip"),
                          step(src, name="s", ptr={"l,r": 1}, check="l == r → loop ends", en="Pointers met.", hi="Pointers mil gaye.", title="meet"),
                          step(src, name="s", ok=[0, 1, 3], vars={"answer": "true"}, final=True, en="Palindrome.", hi="Palindrome.")]
DRY = {"recursive": {"input": 's = "Ab,a"', "steps": s}, "twoPointer": {"input": 's = "Ab,a"', "steps": o}}
