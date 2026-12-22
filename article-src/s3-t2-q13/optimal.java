import java.util.*;

class Solution {
    public List<Integer> spiralOrder(int[][] matrix) {
        List<Integer> ans = new ArrayList<>();
        int top = 0, bottom = matrix.length - 1, left = 0, right = matrix[0].length - 1;   // Step 1: chaar diwaarein
        while (top <= bottom && left <= right) {   // Step 2: jab tak layer bachi
            for (int j = left; j <= right; j++) ans.add(matrix[top][j]);   // → top row: 1 2 3
            top++;   // top andar
            for (int i = top; i <= bottom; i++) ans.add(matrix[i][right]);   // ↓ right column: 6 9
            right--;   // right andar
            if (top <= bottom) {   // row bachi ho tabhi (double read se bacho)
                for (int j = right; j >= left; j--) ans.add(matrix[bottom][j]);
                bottom--;   // ← bottom row padhi, bottom andar
            }
            if (left <= right) {   // column bacha ho tabhi
                for (int i = bottom; i >= top; i--) ans.add(matrix[i][left]);
                left++;   // ↑ left column padha, left andar
            }
        }
        return ans;
    }
}
