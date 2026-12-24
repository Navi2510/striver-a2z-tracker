import java.util.*;

class Solution {
    public int[][] floodFill(int[][] image, int sr, int sc, int color) {
        int n = image.length;
        int[][] img = new int[n][];
        for (int i = 0; i < n; i++) img[i] = image[i].clone();

        // Step 1: purana rang yaad; same ho to kuch nahi karna
        int old = img[sr][sc];
        if (old != color) dfs(img, sr, sc, old, color);
        return img;
    }

    private void dfs(int[][] img, int r, int c, int old, int color) {
        // Step 2: bahar ya alag rang → ruko
        if (r < 0 || r >= img.length || c < 0 || c >= img[0].length || img[r][c] != old) return;

        // Step 3: rang badlo, 4 taraf failo
        img[r][c] = color;
        dfs(img, r + 1, c, old, color);
        dfs(img, r - 1, c, old, color);
        dfs(img, r, c + 1, old, color);
        dfs(img, r, c - 1, old, color);
    }
}
