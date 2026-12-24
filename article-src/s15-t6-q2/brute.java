import java.util.*;

class Solution {
    public List<Integer> articulationPoints(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(e[1]);
            adj.get(e[1]).add(e[0]);   // undirected → dono taraf
        }
        int base = count(V, adj, -1);
        List<Integer> res = new ArrayList<>();

        // Step 1: har node hata ke components gino; badh gaye → articulation point
        for (int x = 0; x < V; x++)
            if (count(V, adj, x) > base) res.add(x);
        if (res.isEmpty()) res.add(-1);
        return res;
    }

    // removed node ko chhod ke components
    private int count(int V, List<List<Integer>> adj, int removed) {
        boolean[] vis = new boolean[V];
        int c = 0;
        for (int i = 0; i < V; i++) {
            if (i == removed || vis[i]) continue;
            c++;
            Deque<Integer> st = new ArrayDeque<>();
            st.push(i);
            vis[i] = true;
            while (!st.isEmpty()) {
                int u = st.pop();
                for (int v : adj.get(u))
                    if (v != removed && !vis[v]) {
                        vis[v] = true;
                        st.push(v);
                    }
            }
        }
        return c;
    }
}
