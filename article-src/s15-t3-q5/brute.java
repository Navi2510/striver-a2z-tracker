import java.util.*;

class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        int V = numCourses;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] p : prerequisites) adj.get(p[1]).add(p[0]);   // [a, b] → pehle b, phir a: b → a
        int[] state = new int[V];
        Deque<Integer> st = new ArrayDeque<>();

        // Step 1: DFS; cycle → khaali array
        for (int i = 0; i < V; i++)
            if (state[i] == 0 && !dfs(i, adj, state, st)) return new int[0];

        // Step 2: stack ka order = course order
        int[] res = new int[V];
        for (int i = 0; i < V; i++) res[i] = st.pop();
        return res;
    }

    // 0 = unvisited, 1 = abhi path pe, 2 = khatam
    private boolean dfs(int u, List<List<Integer>> adj, int[] state, Deque<Integer> st) {
        state[u] = 1;
        for (int v : adj.get(u)) {
            if (state[v] == 1) return false;   // path pe wapas → cycle
            if (state[v] == 0 && !dfs(v, adj, state, st)) return false;
        }
        state[u] = 2;
        st.push(u);   // finish order ka ulta = topo order
        return true;
    }
}
