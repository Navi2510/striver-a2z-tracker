import java.util.*;

class Solution {
    private List<Integer> generateRow(int row) {
        List<Integer> ansRow = new ArrayList<>();
        long ans = 1;
        ansRow.add(1);   // row ka pehla element hamesha 1

        for (int col = 1; col < row; col++) {   // Step 2: baaki values pichhli value se
            ans = ans * (row - col);            // next = prev * (row - col) / col: 1*4/1 = 4
            ans = ans / col;                    // divide (exact)
            ansRow.add((int) ans);
        }

        return ansRow;
    }

    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> ans = new ArrayList<>();

        for (int row = 1; row <= numRows; row++) {   // Step 1: har row generate karo
            ans.add(generateRow(row));
        }

        return ans;
    }
}
