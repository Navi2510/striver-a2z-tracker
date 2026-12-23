class Solution {
    public int kthElement(int[] a, int[] b, int k) {
        int n1 = a.length, n2 = b.length;
        int[] merged = new int[n1 + n2];
        int i = 0, j = 0, t = 0;

        // Step 1: merge
        while (i < n1 && j < n2) merged[t++] = (a[i] <= b[j]) ? a[i++] : b[j++];
        while (i < n1) merged[t++] = a[i++];
        while (j < n2) merged[t++] = b[j++];

        return merged[k - 1];   // Step 2: k 1-based hai
    }
}
