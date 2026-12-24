import java.util.*;

class Solution {
    public int[] findOrder(int numCourses, int[][] prerequisites) {
        int V = numCourses;
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] p : prerequisites) adj.get(p[1]).add(p[0]);   // [a, b] → pehle b, phir a: b → a

        // Step 1: indegree = kitne arrows andar aate
        int[] indeg = new int[V];
        for (int u = 0; u < V; u++)
            for (int v : adj.get(u)) indeg[v]++;

        // Step 2: indegree 0 wale (kisi pe depend nahi) queue me
        Queue<Integer> q = new LinkedList<>();
        for (int i = 0; i < V; i++)
            if (indeg[i] == 0) q.add(i);

        // Step 3: nikaalo, order me daalo, uske arrows hatao → naye 0 queue me
        List<Integer> order = new ArrayList<>();
        while (!q.isEmpty()) {
            int u = q.poll();
            order.add(u);
            for (int v : adj.get(u))
                if (--indeg[v] == 0) q.add(v);
        }

        // Step 4: sab aaye → order; warna cycle → khaali
        if (order.size() < V) return new int[0];
        int[] res = new int[V];
        for (int i = 0; i < V; i++) res[i] = order.get(i);
        return res;
    }
}
