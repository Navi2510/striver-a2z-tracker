class Solution {
public:
    vector<vector<int>> floodFill(vector<vector<int>>& image, int sr, int sc, int color) {
        int n = image.size(), m = image[0].size(), old = image[sr][sc];
        vector<vector<int>> img = image;
        if (old == color) return img;   // kuch badalna hi nahi

        // Step 1: BFS start cell se
        queue<pair<int, int>> q;
        q.push({sr, sc});
        img[sr][sc] = color;
        int dr[] = {-1, 1, 0, 0}, dc[] = {0, 0, -1, 1};
        while (!q.empty()) {
            auto [r0, c0] = q.front();
            q.pop();

            // Step 2: same purane rang wale padosi → naya rang, queue
            for (int d = 0; d < 4; d++) {
                int r = r0 + dr[d], c = c0 + dc[d];
                if (r >= 0 && r < n && c >= 0 && c < m && img[r][c] == old) {
                    img[r][c] = color;
                    q.push({r, c});
                }
            }
        }
        return img;
    }
};
