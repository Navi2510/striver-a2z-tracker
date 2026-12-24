import java.util.*;

class Solution {
    public String findOrder(String[] dict, int k) {
        // Step 1: letters = nodes; har pair of adjacent words se ek rule (arrow)
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < k; i++) adj.add(new ArrayList<>());
        for (int i = 0; i + 1 < dict.length; i++) {
            String a = dict[i], b = dict[i + 1];
            int len = Math.min(a.length(), b.length());
            for (int j = 0; j < len; j++) {
                if (a.charAt(j) != b.charAt(j)) {
                    // Step 2: pehla alag letter → a ka letter pehle aata
                    adj.get(a.charAt(j) - 'a').add(b.charAt(j) - 'a');
                    break;
                }
            }
        }

        // Step 3: letters pe topo sort (Kahn)
        int V = k;

        // Step 4: indegree = kitne arrows andar aate
        int[] indeg = new int[V];
        for (int u = 0; u < V; u++)
            for (int v : adj.get(u)) indeg[v]++;

        // Step 5: indegree 0 wale (kisi pe depend nahi) queue me
        Queue<Integer> q = new LinkedList<>();
        for (int i = 0; i < V; i++)
            if (indeg[i] == 0) q.add(i);

        // Step 6: nikaalo, order me daalo, uske arrows hatao → naye 0 queue me
        List<Integer> order = new ArrayList<>();
        while (!q.isEmpty()) {
            int u = q.poll();
            order.add(u);
            for (int v : adj.get(u))
                if (--indeg[v] == 0) q.add(v);
        }
        StringBuilder sb = new StringBuilder();
        for (int x : order) sb.append((char) ('a' + x));
        return sb.toString();
    }
}
