# striver-a2z-tracker

Striver A2Z DSA sheet tracker (GitHub Pages + Supabase sync) with Striver-style articles.

## Articles

Questions that have an article show a **📖 Article** pill. An article opens at `#a/<question-id>`
(e.g. `#a/s3-t1-q2`) and has:

- problem + examples, "understand the problem"
- every approach (brute / better / optimal, more than one optimal where they exist):
  intuition with an example → simple algo + one-liner → pseudocode → Java / C++ code →
  dry run table + dry run picture cards → complexity
- gotchas table and key points
- English / Hinglish toggle and Java / C++ toggle (remembered)

Question ids: `s<step>-t<sub-topic>-q<question>`, the same ids used for progress.

### Adding an article

1. Create `article-src/<id>/article.json` (copy an existing one).
2. Write each approach's `algo` as detailed, code-like steps (variables, data structures, loops, conditions, return). Indent a step with 4 spaces to nest it under a loop/if.
3. Add one code file per approach: `<key>.java` and `<key>.cpp`.
4. Optional `dry.py` builds the dry runs from a real simulation (`tools/dryhelp.py`).
5. Run `python3 tools/build_articles.py` → writes `articles/<id>.json` and `articles/index.json`.
6. Commit `article-src/`, `articles/` and push.

Theory topics use `"type": "topic"` with `sections` (heading, body, optional `codeKey`, `output`, `dry`).

## Done so far

- Step 1 → Learn the Basics (31/31)
- Step 2 → Sorting (7/7)
- Step 3 → Arrays → Easy (14/14), Medium (14/14), Hard (12/12)
- Step 4 → Binary Search → BS on 1D Arrays (13/13), BS on Answers (14/14), BS on 2D Arrays (5/5) — every question also has a "First Principles" section
- Step 5 → Strings → Basic & Easy (7/7), Medium (8/8) — "Reverse Every Word" uses LeetCode 557 (q2 already covers LeetCode 151)
- Step 6 → Linked List → Intro to LL (5/5), Intro to DLL (4/4), Medium LL (15/15), Medium DLL (3/3), Hard LL (4/4) — linked-list dry-run cards draw arrows, ⇄ for DLL and a dashed back-arrow for loops
- Step 7 → Recursion → Get a strong hold (5/5), Subsequences pattern (12/12, incl. the patterns theory page), Trying out all combos / Hard (8/8)
- Step 8 → Bit Manipulation → Learn (8/8, incl. theory page), Interview problems (5/5), Advanced maths (5/5)
- Step 9 → Stack & Queues → Learning (8/8), Prefix/Infix/Postfix (6/6), Monotonic stack (11/11), Implementation (5/5 incl. LRU, LFU)
- Step 10 → Sliding Window & Two Pointer → Medium (8/8), Hard (4/4)
- Step 11 → Heaps → Learning (4/4), Medium (7/7), Hard (6/6)
- Step 12 → Greedy → Easy (5/5), Medium/Hard (11/11)
- Step 13 → Binary Trees → Traversals (13/13), Medium (12/12), Hard (14/14) — dry runs draw the full tree at every step
- Step 14 → Binary Search Trees → Concepts (3/3), Practice (13/13)
- Step 15 → Graphs → Learning (6/6), BFS/DFS (14/14), Topo Sort (7/7), Shortest Path (13/13), MST / Disjoint Set (11/11), Other (3/3) — dry runs draw the full graph at every step
