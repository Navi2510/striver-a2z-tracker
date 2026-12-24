import java.util.*;

class Solution {
    public int[] shortestPath(int N, int M, int[][] edges) {
        int V = N;
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(new int[] {e[1], e[2]});   // directed, weight

        // Step 1: topo order (DFS + stack)
        boolean[] vis = new boolean[V];
        Deque<Integer> st = new ArrayDeque<>();
        for (int i = 0; i < V; i++)
            if (!vis[i]) topo(i, adj, vis, st);

        // Step 2: topo order me relax → node tak aane wale saare edges pehle hi process
        final int INF = Integer.MAX_VALUE;
        int[] dist = new int[V];
        Arrays.fill(dist, INF);
        dist[0] = 0;
        while (!st.isEmpty()) {
            int u = st.pop();
            if (dist[u] == INF) continue;   // source se pahunch hi nahi
            for (int[] e : adj.get(u))
                if (dist[u] + e[1] < dist[e[0]]) dist[e[0]] = dist[u] + e[1];
        }

        // Step 3: unreachable → −1
        for (int i = 0; i < V; i++)
            if (dist[i] == INF) dist[i] = -1;
        return dist;
    }

    private void topo(int u, List<List<int[]>> adj, boolean[] vis, Deque<Integer> st) {
        vis[u] = true;
        for (int[] e : adj.get(u))
            if (!vis[e[0]]) topo(e[0], adj, vis, st);
        st.push(u);
    }
}
