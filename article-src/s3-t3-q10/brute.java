class Solution {
    public long numberOfInversions(int[] a) {
        int n = a.length;
        long cnt = 0;
        for (int i = 0; i < n; i++) {
            for (int j = i + 1; j < n; j++) {
                if (a[i] > a[j]) cnt++;                   // a bigger element before a smaller one
            }
        }
        return cnt;
    }
}
