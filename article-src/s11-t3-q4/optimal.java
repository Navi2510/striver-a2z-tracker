import java.util.*;

class Solution {
    public List<Integer> maxCombinations(int[] a, int[] b, int k) {
        int n = a.length;
        int[] A = a.clone(), B = b.clone();
        Arrays.sort(A);

        Arrays.sort(B);                                                         // Step 1: dono sort
        PriorityQueue<int[]> pq = new PriorityQueue<>((x, y) -> y[0] - x[0]);   // max-heap: {sum, i, j}
        Set<Long> seen = new HashSet<>();                                       // (i, j) dobara na aaye
        pq.add(new int[] {A[n - 1] + B[n - 1], n - 1, n - 1});                  // sabse bada sum: dono ke last
        seen.add((long) (n - 1) * n + (n - 1));
        List<Integer> ans = new ArrayList<>();
        while (ans.size() < k) {
            int[] top = pq.poll();   // Step 2: sabse bada sum nikaalo
            ans.add(top[0]);
            int i = top[1], j = top[2];

            if (i > 0 && seen.add((long) (i - 1) * n + j))   // Step 3: agle candidates (i-1, j)
                pq.add(new int[] {A[i - 1] + B[j], i - 1, j});
            if (j > 0 && seen.add((long) i * n + (j - 1)))   // aur (i, j-1)
                pq.add(new int[] {A[i] + B[j - 1], i, j - 1});
        }
        return ans;
    }
}
