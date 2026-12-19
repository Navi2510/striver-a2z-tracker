import java.util.*;

class Solution {
    public double minmaxGasDist(int[] stations, int k) {
        int n = stations.length;
        int[] howMany = new int[n - 1];
        // max-heap of {section length, gap index}
        PriorityQueue<double[]> pq = new PriorityQueue<>((a, b) -> Double.compare(b[0], a[0]));
        for (int i = 0; i < n - 1; i++) pq.add(new double[]{stations[i + 1] - stations[i], i});
        for (int s = 1; s <= k; s++) {
            double[] top = pq.poll();                 // longest section right now
            int i = (int) top[1];
            howMany[i]++;
            double diff = stations[i + 1] - stations[i];
            pq.add(new double[]{diff / (howMany[i] + 1), i});
        }
        return pq.peek()[0];
    }
}
