import java.util.*;

class Solution {
    public List<Integer> topoSort(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(e[1]);   // directed u → v
        boolean[] vis = new boolean[V];
        Deque<Integer> st = new ArrayDeque<>();

        // Step 1: har unvisited node se DFS
        for (int i = 0; i < V; i++)
            if (!vis[i]) dfs(i, adj, vis, st);

        // Step 3: stack ka top se neeche = topo order
        List<Integer> res = new ArrayList<>();
        while (!st.isEmpty()) res.add(st.pop());
        return res;
    }

    private void dfs(int u, List<List<Integer>> adj, boolean[] vis, Deque<Integer> st) {
        vis[u] = true;
        for (int v : adj.get(u))
            if (!vis[v]) dfs(v, adj, vis, st);

        // Step 2: saare aage wale ho gaye → ab u ko stack pe (u unse pehle aayega)
        st.push(u);
    }
}
