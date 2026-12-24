import sys
from dryhelp import step, arr, tree, tstep
from treesim import card, lst, build, path_to

from treesim import rec_trav
DRY = {"optimal": {"input": "root = [1, 2, 3, 4, 5, null, 6]", "steps": rec_trav([1, 2, 3, 4, 5, None, 6], "post")}}
