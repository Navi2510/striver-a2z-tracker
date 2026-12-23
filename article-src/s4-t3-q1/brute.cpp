class Solution {
public:
    int rowWithMax1s(vector<vector<int>>& mat) {
        int bestCnt = 0, index = -1;

        for (int i = 0; i < (int)mat.size(); i++) {   // Step 1: har row
            int cnt = 0;
            for (int v : mat[i]) cnt += v;   // is row ke 1s gino

            if (cnt > bestCnt) {   // Step 2: zyada → naya best (tie pe pehli row)
                bestCnt = cnt;
                index = i;
            }
        }

        return index;
    }
};
