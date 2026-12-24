import java.util.*;

class Solution {
    public int kosaraju(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(e[1]);   // directed u → v

        // Step 1: DFS, finish hone ke order me stack (jo sabse der me khatam wo upar)
        boolean[] vis = new boolean[V];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < V; i++)
            if (!vis[i]) dfs1(i, adj, vis, st);

        // Step 2: saare arrows ulte
        List<List<Integer>> rev = new ArrayList<>();
        for (int i = 0; i < V; i++) rev.add(new ArrayList<>());
        for (int[] e : edges) rev.get(e[1]).add(e[0]);

        // Step 3: stack ke order me ulte graph pe DFS; har naya DFS = ek SCC
        Arrays.fill(vis, false);
        int cnt = 0;
        while (!st.isEmpty()) {
            int u = st.pop();
            if (!vis[u]) {
                cnt++;
                dfs2(u, rev, vis);
            }
        }
        return cnt;
    }

    private void dfs1(int u, List<List<Integer>> adj, boolean[] vis, Deque<Integer> st) {
        vis[u] = true;
        for (int v : adj.get(u))
            if (!vis[v]) dfs1(v, adj, vis, st);
        st.push(u);
    }

    private void dfs2(int u, List<List<Integer>> rev, boolean[] vis) {
        vis[u] = true;
        for (int v : rev.get(u))
            if (!vis[v]) dfs2(v, rev, vis);
    }
}
