import java.util.*;

class Solution {
    private long nCr(int n, int r) {
        long res = 1;
        for (int i = 0; i < r; i++) {
            res = res * (n - i);   // nCr: upar ka agla term multiply
            res = res / (i + 1);   // neeche ka agla term divide (hamesha exact)
        }

        return res;
    }

    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> ans = new ArrayList<>();

        for (int row = 1; row <= numRows; row++) {   // Step 1: har row
            List<Integer> temp = new ArrayList<>();

            for (int col = 1; col <= row; col++) {   // Step 2: har column

                temp.add((int) nCr(row - 1, col - 1));   // Step 3: value = (row-1)C(col-1)
            }

            ans.add(temp);
        }

        return ans;
    }
}
