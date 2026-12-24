import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

V = [1, 2, 3, 4, 5, None, 6]
from treesim import rec_trav
DRY = {"trav": {"input": "tree [1, 2, 3, 4, 5, null, 6], preorder", "steps": rec_trav(V, "pre")}}
