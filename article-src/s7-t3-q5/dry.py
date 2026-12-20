from dryhelp import rec, arr
S = "aaab"
b = [rec(["cb(0)", "a→cb(1)", "a→cb(2)", "a→cb(3)"], extra=[arr(list(S), "s", ok=[0, 1, 2], hl=[3])], check='"b" not a word → false', en="Path a|a|a fails.", hi="a|a|a fail.", title="a|a|a"),
     rec(["cb(0)", "a→cb(1)", "a→cb(2)"], extra=[arr(list(S), "s", ok=[0, 1])], check='"ab" no → cb(2) = false', en="start 2 fails.", hi="start 2 fail.", title="cb(2)=F"),
     rec(["cb(0)", "a→cb(1)", "aa→cb(3)"], extra=[arr(list(S), "s", ok=[0, 1, 2])], check="cb(3) solved AGAIN → false", en="Repeated work.", hi="Kaam repeat.", title="repeat"),
     rec(["cb(0)", "aa→cb(2)"], extra=[arr(list(S), "s", ok=[0, 1])], check="cb(2) solved AGAIN → false", en="Repeated again.", hi="Phir repeat.", title="repeat"),
     rec([], vars={"answer": "false"}, final=True, en="Same suffixes solved many times.", hi="Same suffixes kai baar solve.")]
o = [rec(["cb(0)", "cb(1)", "cb(2)", "cb(3)"], extra=[arr(["?", "?", "?", "F"], "memo", ok=[3])], check="cb(3): 'b' no → memo[3] = F", en="Store false.", hi="False store.", title="memo 3"),
     rec(["cb(0)", "cb(1)", "cb(2)"], extra=[arr(["?", "?", "F", "F"], "memo", ok=[2])], check="cb(2): a→cb(3)=F (memo), ab no → memo[2] = F", en="Store false.", hi="False store.", title="memo 2"),
     rec(["cb(0)", "cb(1)"], extra=[arr(["?", "F", "F", "F"], "memo", ok=[1])], check="cb(1): a→memo[2]=F, aa→memo[3]=F → F", en="Answers read from memo.", hi="Answers memo se.", title="memo 1"),
     rec(["cb(0)"], extra=[arr(["F", "F", "F", "F"], "memo", ok=[0])], check="cb(0): a→memo[1]=F, aa→memo[2]=F → F", en="Each start solved once.", hi="Har start ek baar.", title="memo 0"),
     rec([], vars={"answer": "false"}, final=True, en="false, with no repeated work.", hi="false, bina repeat kaam.")]
DRY = {"brute": {"input": 's = "aaab", dict = [a, aa]', "steps": b}, "optimal": {"input": 's = "aaab", dict = [a, aa]', "steps": o}}
