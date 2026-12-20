from dryhelp import mstep
G0 = [["5", "3", "."], ["6", ".", "."], [".", "9", "8"]]
o = [mstep(G0, hl=[(0, 2)], check="first empty cell (0,2) in the top-left box", en="Top-left 3×3 box of the real puzzle.", hi="Real puzzle ka top-left 3×3 box.", title="find"),
     mstep([["5", "3", "1"], ["6", ".", "."], [".", "9", "8"]], hl=[(0, 2)], check="try 1: row {5,3,7}, column {8}, box {5,3,6,9,8} → valid, place, recurse", en="Valid now — but maybe wrong later.", hi="Abhi valid — par baad me galat ho sakta.", title="try 1"),
     mstep(G0, hl=[(0, 2)], check="deeper cells hit a dead end → erase 1; 2 also fails later", en="Backtrack to this cell.", hi="Is cell pe backtrack.", title="undo"),
     mstep([["5", "3", "4"], ["6", ".", "."], [".", "9", "8"]], ok=[(0, 2)], check="try 4 (3 is in the row) → rest of the board succeeds", en="The right digit.", hi="Sahi digit.", title="place 4"),
     mstep([["5", "3", "4"], ["6", "7", "2"], ["1", "9", "8"]], ok=[(1, 1), (1, 2), (2, 0)], check="later cells filled the same way", en="Box complete.", hi="Box complete.", title="fill"),
     mstep([["5", "3", "4"], ["6", "7", "2"], ["1", "9", "8"]], final=True, check="whenever a cell has no valid digit → erase and backtrack", en="Recursion returns true once no '.' is left.", hi="Koi '.' na bache to recursion true return.")]
DRY = {"optimal": {"input": "top-left box of LeetCode example 1", "steps": o}}
