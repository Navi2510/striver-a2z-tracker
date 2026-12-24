import java.util.*;

class Main {
    static int V = 5;
    static int[][] edges = {{0, 1, 10}, {0, 2, 1}, {2, 3, 1}, {3, 1, 1}, {1, 4, 1}};

    // relax karte waqt ginte hain kitni baar nodes nikle (pops)
    static int run(boolean usePQ, int[] dist) {
        List<List<int[]>> adj = new ArrayList<>();
        for (int i = 0; i < V; i++) adj.add(new ArrayList<>());
        for (int[] e : edges) {
            adj.get(e[0]).add(new int[] {e[1], e[2]});
            adj.get(e[1]).add(new int[] {e[0], e[2]});
        }
        Arrays.fill(dist, Integer.MAX_VALUE);
        dist[0] = 0;
        Queue<int[]> q = usePQ ? new PriorityQueue<>((a, b) -> a[0] - b[0]) : new LinkedList<>();
        q.add(new int[] {0, 0});
        int pops = 0;
        while (!q.isEmpty()) {
            int[] t = q.poll();
            pops++;
            if (t[0] > dist[t[1]]) continue;   // purani entry
            for (int[] e : adj.get(t[1]))
                if (t[0] + e[1] < dist[e[0]]) {
                    dist[e[0]] = t[0] + e[1];
                    q.add(new int[] {dist[e[0]], e[0]});
                }
        }
        return pops;
    }

    public static void main(String[] args) {
        int[] d1 = new int[V], d2 = new int[V];
        int a = run(false, d1), b = run(true, d2);
        System.out.println("queue pops: " + a + ", dist " + Arrays.toString(d1));
        System.out.println("pq pops: " + b + ", dist " + Arrays.toString(d2));
    }
}
