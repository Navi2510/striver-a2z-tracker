import java.util.*;

class Solution {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int n = image.length, m = image[0].length, old = image[sr][sc];
        int[][] img = new int[n][];
        for (int i = 0; i < n; i++) img[i] = image[i].clone();
        if (old == color) return img;   // kuch badalna hi nahi

        // Step 1: BFS start cell se
        Queue<int[]> q = new LinkedList<>();
        q.add(new int[] {sr, sc});
        img[sr][sc] = color;
        int[] dr = {-1, 1, 0, 0}, dc = {0, 0, -1, 1};
        while (!q.isEmpty()) {
            int[] c = q.poll();

            // Step 2: same purane rang wale padosi → naya rang, queue
            for (int d = 0; d < 4; d++) {
                int r = c[0] + dr[d], cc = c[1] + dc[d];
                if (r >= 0 && r < n && cc >= 0 && cc < m && img[r][cc] == old) {
                    img[r][cc] = color;
                    q.add(new int[] {r, cc});
                }
            }
        }
        return img;
    }
}
