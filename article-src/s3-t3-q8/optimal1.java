import java.util.Arrays;

class Solution {
    public void mergeArrays(long[] a, long[] b) {
        int n = a.length, m = b.length;

        int left = n - 1, right = 0;   // Step 1: a ka end, b ka start
        while (left >= 0 && right < m) {
            if (a[left] > b[right]) {   // a ka bada b ke chhote se bada → galat array me
                long t = a[left];       // swap: 10 ↔ 2
                a[left] = b[right];
                b[right] = t;
                left--;
                right++;
            } else break;   // baaki sab sahi array me
        }

        Arrays.sort(a);   // Step 2: dono ko alag sort
        Arrays.sort(b);
    }
}
