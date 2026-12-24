import java.util.*;

class Solution {
    public List<Integer> eventualSafeNodes(int[][] graph) {
        int V = graph.length;
        int[] state = new int[V];   // 0 = unvisited, 1 = path pe / unsafe, 2 = safe

        // Step 1: har node pe DFS; cycle tak pahunche → unsafe
        for (int i = 0; i < V; i++)
            if (state[i] == 0) dfs(i, graph, state);

        // Step 3: state 2 wale safe
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < V; i++)
            if (state[i] == 2) res.add(i);
        return res;
    }

    private boolean dfs(int u, int[][] g, int[] state) {
        state[u] = 1;
        for (int v : g[u]) {
            // Step 2: path pe node ya unsafe node tak pahunche → u bhi unsafe (state 1 hi rehta)
            if (state[v] == 1) return false;
            if (state[v] == 0 && !dfs(v, g, state)) return false;
        }
        state[u] = 2;   // saare raaste safe → safe
        return true;
    }
}
