class Solution {
public:
    int celebrity(vector<vector<int>>& mat) {
        int n = mat.size(), top = 0, down = n - 1;
        while (top < down) {
            if (mat[top][down] == 1) top++;                // top knows someone -> not a celebrity
            else down--;                                   // top doesn't know down -> down not known by all
        }
        for (int i = 0; i < n; i++) {                      // verify the last candidate
            if (i == top) continue;
            if (mat[top][i] == 1 || mat[i][top] == 0) return -1;
        }
        return top;
    }
};
