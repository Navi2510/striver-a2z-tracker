import java.util.*;

class Solution {
    public int celebrity(int[][] mat) {
        int n = mat.length, top = 0, down = n - 1;
        while (top < down) {
            if (mat[top][down] == 1) top++;                // top knows someone -> not a celebrity
            else down--;                                   // nobody knows down?  top doesn't -> down out
        }
        for (int i = 0; i < n; i++) {                      // verify the last candidate
            if (i == top) continue;
            if (mat[top][i] == 1 || mat[i][top] == 0) return -1;
        }
        return top;
    }
}
