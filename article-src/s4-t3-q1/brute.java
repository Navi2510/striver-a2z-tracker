class Solution {
    public int rowWithMax1s(int[][] mat) {
        int bestCnt = 0, index = -1;
        for (int i = 0; i < mat.length; i++) {
            int cnt = 0;
            for (int v : mat[i]) cnt += v;            // count 1s in row i
            if (cnt > bestCnt) { bestCnt = cnt; index = i; }   // strictly more: first row wins ties
        }
        return index;
    }
}
