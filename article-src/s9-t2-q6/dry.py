from dryhelp import step, arr
o = [step(arrays=[arr(list("a-b-c"), "s")], check="reverse → c-b-a", en="Mirror the string.", hi="String mirror.", title="reverse"),
     step(arrays=[arr(list("c-b-a"), "r"), arr(["-"], "stack"), arr(list("cb"), "ans")], check="c, push −, b; next '−' has EQUAL prec → don't pop (+,−,*,/ rule)", en="Flipped associativity.", hi="Ulti associativity.", title="scan"),
     step(arrays=[arr(["-", "-"], "stack"), arr(list("cba"), "ans")], check="push −, a → out", en="Both − wait.", hi="Dono − wait.", title="scan"),
     step(arrays=[arr(list("cba--"), "ans")], check="end: pop both", en="Postfix of the mirror.", hi="Mirror ka postfix.", title="flush"),
     step(arrays=[arr(list("--abc"), "prefix", ok=[0, 1, 2, 3, 4])], final=True, check="reverse → --abc = (a−b)−c ✅", en="Left-assoc kept.", hi="Left-assoc bana raha.")]
DRY = {"optimal": {"input": "a-b-c", "steps": o}}
