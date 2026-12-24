import java.util.*;

class Solution {
    public List<List<Integer>> criticalConnections(int n, List<List<Integer>> connections) {
        List<List<Integer>> res = new ArrayList<>();

        // Step 1: har edge ko hata ke dekho: kya u ab bhi v tak pahunchta?
        for (int skip = 0; skip < connections.size(); skip++) {
            List<List<Integer>> adj = new ArrayList<>();
            for (int i = 0; i < n; i++) adj.add(new ArrayList<>());
            for (int i = 0; i < connections.size(); i++) {
                if (i == skip) continue;
                int a = connections.get(i).get(0), b = connections.get(i).get(1);
                adj.get(a).add(b);
                adj.get(b).add(a);
            }
            int u = connections.get(skip).get(0), v = connections.get(skip).get(1);

            // Step 2: nahi pahunchta → ye edge bridge
            if (!reach(u, v, adj, new boolean[n])) res.add(connections.get(skip));
        }
        return res;
    }

    private boolean reach(int u, int target, List<List<Integer>> adj, boolean[] vis) {
        if (u == target) return true;
        vis[u] = true;
        for (int x : adj.get(u))
            if (!vis[x] && reach(x, target, adj, vis)) return true;
        return false;
    }
}
