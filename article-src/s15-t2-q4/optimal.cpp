class Solution {
public:
    vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int color) {
        vector<vector<int>> img = image;

        // Step 1: purana rang yaad; same ho to kuch nahi karna
        int old = img[sr][sc];
        if (old != color) dfs(img, sr, sc, old, color);
        return img;
    }

    void dfs(vector<vector<int>>& img, int r, int c, int old, int color) {
        // Step 2: bahar ya alag rang → ruko
        if (r < 0 || r >= (int)img.size() || c < 0 || c >= (int)img[0].size() || img[r][c] != old) return;

        // Step 3: rang badlo, 4 taraf failo
        img[r][c] = color;
        dfs(img, r + 1, c, old, color);
        dfs(img, r - 1, c, old, color);
        dfs(img, r, c + 1, old, color);
        dfs(img, r, c - 1, old, color);
    }
};
