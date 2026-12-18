import java.util.Arrays;

class Solution {
    public void mergeArrays(long[] a, long[] b) {
        int n = a.length, m = b.length;
        int left = n - 1, right = 0;
        while (left >= 0 && right < m) {
            if (a[left] > b[right]) {                     // a's big one belongs in b
                long t = a[left]; a[left] = b[right]; b[right] = t;
                left--;
                right++;
            } else break;                                 // everything is in its correct array
        }
        Arrays.sort(a);
        Arrays.sort(b);
    }
}
