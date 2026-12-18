import java.util.*;

class Solution {
    private long nCr(int n, int r) {
        long res = 1;
        for (int i = 0; i < r; i++) {
            res = res * (n - i);                  // multiply the next top term
            res = res / (i + 1);                  // divide the next bottom term (always exact)
        }
        return res;
    }

    public List<List<Integer>> generate(int numRows) {
        List<List<Integer>> ans = new ArrayList<>();
        for (int row = 1; row <= numRows; row++) {
            List<Integer> temp = new ArrayList<>();
            for (int col = 1; col <= row; col++) {
                temp.add((int) nCr(row - 1, col - 1));   // element = (row-1) C (col-1)
            }
            ans.add(temp);
        }
        return ans;
    }
}
