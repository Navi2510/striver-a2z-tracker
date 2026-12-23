class Solution {
    public int kthElement(int[] a, int[] b, int k) {
        int n1 = a.length, n2 = b.length;
        int i = 0, j = 0, cnt = 0;

        while (i < n1 || j < n2) {   // Step 1: merge jaisa chalo
            int v;
            if (j == n2 || (i < n1 && a[i] <= b[j]))
                v = a[i++];
            else
                v = b[j++];
            cnt++;

            if (cnt == k) return v;   // Step 2: k-th pe stop
        }

        return -1;
    }
}
