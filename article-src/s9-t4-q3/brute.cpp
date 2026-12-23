class Solution {
public:
    int celebrity(vector<vector<int>>& mat) {
        int n = mat.size();
        vector<int> knowsMe(n, 0), iKnow(n, 0);
        for (int i = 0; i < n; i++)
            for (int j = 0; j < n; j++)

                if (i != j && mat[i][j] == 1) {   // Step 1: kaun kisko jaanta, gino
                    iKnow[i]++;
                    knowsMe[j]++;
                }
        for (int i = 0; i < n; i++)

            if (knowsMe[i] == n - 1 && iKnow[i] == 0) return i;   // Step 2: sab jaante, wo kisi ko nahi → celebrity
        return -1;
    }
};
