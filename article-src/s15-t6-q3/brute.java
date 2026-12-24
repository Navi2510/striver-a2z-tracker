import java.util.*;

class Solution {
    public int kosaraju(int V, int[][] edges) {
        List<List<Integer>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) adj.get(e[0]).add(e[1]);   // directed u → v

        // Step 1: har node se BFS → reach[i][j] = i se j pahunch sakte
        boolean[][] reach = new boolean[V][V];
        for (int s = 0; s < V; s++) {
            Queue<Integer> q = new LinkedList<>();
            q.add(s);
            reach[s][s] = true;
            while (!q.isEmpty()) {
                int u = q.poll();
                for (int v : adj.get(u))
                    if (!reach[s][v]) {
                        reach[s][v] = true;
                        q.add(v);
                    }
            }
        }

        // Step 2: i aur j ek SCC me ⇔ dono ek dusre tak pahunchte; groups gino
        boolean[] done = new boolean[V];
        int cnt = 0;
        for (int i = 0; i < V; i++) {
            if (done[i]) continue;
            cnt++;
            for (int j = 0; j < V; j++)
                if (reach[i][j] && reach[j][i]) done[j] = true;
        }
        return cnt;
    }
}
