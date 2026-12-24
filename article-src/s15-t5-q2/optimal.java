import java.util.*;

class Solution {
    public int spanningTree(int V, int[][] edges) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[] {e[1], e[2]});
            adj.get(e[1]).add(new int[] {e[0], e[2]});
        }

        // Step 1: min-heap of {weight, node}; node 0 se shuru (cost 0)
        PriorityQueue<int[]> pq = new PriorityQueue<>((a, b) -> a[0] - b[0]);
        pq.add(new int[] {0, 0});
        boolean[] inTree = new boolean[V];
        int sum = 0;

        while (!pq.isEmpty()) {
            int[] t = pq.poll();
            int w = t[0], u = t[1];

            // Step 2: pehle se tree me → skip (warna cycle)
            if (inTree[u]) continue;
            inTree[u] = true;
            sum += w;

            // Step 3: u se bahar jaane wale saare edges heap me
            for (int[] e : adj.get(u))
                if (!inTree[e[0]]) pq.add(new int[] {e[1], e[0]});
        }
        return sum;
    }
}
