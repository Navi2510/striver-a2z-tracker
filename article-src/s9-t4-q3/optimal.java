import java.util.*;

class Solution {
    public int celebrity(int[][] mat) {
        int n = mat.length, top = 0, down = n - 1;   // Step 1: do pointers
        while (top < down) {
            if (mat[top][down] == 1)
                top++;   // top kisi ko jaanta → top out
            else
                down--;   // top down ko nahi jaanta → down out
        }

        for (int i = 0; i < n; i++) {   // Step 2: bache candidate ko verify
            if (i == top) continue;
            if (mat[top][i] == 1 || mat[i][top] == 0) return -1;   // wo kisi ko jaane ya koi use na jaane → -1
        }

        return top;
    }
}
