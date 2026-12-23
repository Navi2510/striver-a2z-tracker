class Solution {
    public double findMedianSortedArrays(int[] a, int[] b) {
        int n1 = a.length, n2 = b.length, n = n1 + n2;
        int[] merged = new int[n];
        int i = 0, j = 0, k = 0;

        // Step 1: dono merge
        while (i < n1 && j < n2) merged[k++] = (a[i] <= b[j]) ? a[i++] : b[j++];
        while (i < n1) merged[k++] = a[i++];
        while (j < n2) merged[k++] = b[j++];

        if (n % 2 == 1) return merged[n / 2];   // Step 2: odd → beech wala, even → do ka average
        return (merged[n / 2 - 1] + (double) merged[n / 2]) / 2.0;
    }
}
