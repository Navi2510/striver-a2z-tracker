import java.util.*;

class Solution {
    public List<Integer> eventualSafeNodes(int[][] graph) {
        int V = graph.length;

        // Step 1: arrows ulte karo; outdegree 0 (terminal) → reversed me indegree 0
        List<List<Integer>> rev = new ArrayList<>();
        for (int i = 0; i < V; i++) rev.add(new ArrayList<>());
        int[] indeg = new int[V];
        for (int u = 0; u < V; u++)
            for (int v : graph[u]) {
                rev.get(v).add(u);
                indeg[u]++;   // u ki asli outdegree
            }

        // Step 2: Kahn — terminal nodes se shuru; jinke saare raaste safe hon wo nikalte
        Queue<Integer> q = new LinkedList<>();
        for (int i = 0; i < V; i++)
            if (indeg[i] == 0) q.add(i);
        boolean[] safe = new boolean[V];
        while (!q.isEmpty()) {
            int u = q.poll();
            safe[u] = true;
            for (int p : rev.get(u))
                if (--indeg[p] == 0) q.add(p);
        }

        // Step 3: sorted safe list
        List<Integer> res = new ArrayList<>();
        for (int i = 0; i < V; i++)
            if (safe[i]) res.add(i);
        return res;
    }
}
