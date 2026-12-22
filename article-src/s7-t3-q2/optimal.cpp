class Solution {
public:
    bool dfs(vector<vector<char>>& b, const string& word, int i, int r, int c) {
        if (i == (int)word.size()) return true;   // base case: saare letters match
        if (r < 0 || c < 0 || r >= (int)b.size() || c >= (int)b[0].size() || b[r][c] != word[i]) return false;   // bahar ya galat letter → false
        char saved = b[r][c];
        b[r][c] = '#';   // Step 1: is path pe used mark
        bool found = dfs(b, word, i + 1, r + 1, c) || dfs(b, word, i + 1, r - 1, c)   // Step 2: chaaron taraf agla letter dhoondo
                  || dfs(b, word, i + 1, r, c + 1) || dfs(b, word, i + 1, r, c - 1);
        b[r][c] = saved;   // Step 3: backtrack: mark hatao
        return found;
    }
    bool exist(vector<vector<char>>& board, string word) {
        for (int r = 0; r < (int)board.size(); r++)
            for (int c = 0; c < (int)board[0].size(); c++)
                if (dfs(board, word, 0, r, c)) return true;   // har cell se start try
        return false;
    }
};
