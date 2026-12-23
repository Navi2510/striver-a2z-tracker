class Solution {
    public double findMedianSortedArrays(int[] a, int[] b) {
        int n1 = a.length, n2 = b.length;
        if (n1 > n2) return findMedianSortedArrays(b, a);   // chhote array pe binary search
        int n = n1 + n2;

        int left = (n1 + n2 + 1) / 2;   // Step 1: left half ka size
        int low = 0, high = n1;
        while (low <= high) {
            int mid1 = (low + high) >> 1;                            // Step 2: a se kitne lo
            int mid2 = left - mid1;                                  // b se baaki
            int l1 = (mid1 > 0) ? a[mid1 - 1] : Integer.MIN_VALUE;   // left side ke border values (khaali ho to -inf)
            int l2 = (mid2 > 0) ? b[mid2 - 1] : Integer.MIN_VALUE;
            int r1 = (mid1 < n1) ? a[mid1] : Integer.MAX_VALUE;   // right side ke border (khaali ho to +inf)
            int r2 = (mid2 < n2) ? b[mid2] : Integer.MAX_VALUE;

            if (l1 <= r2 && l2 <= r1) {                    // Step 3: valid split: left ka har ≤ right ka har
                if (n % 2 == 1) return Math.max(l1, l2);   // odd → left ka max, even → (left max + right min)/2
                return (Math.max(l1, l2) + (double) Math.min(r1, r2)) / 2.0;
            } else if (l1 > r2)
                high = mid1 - 1;   // a se zyada liye → kam karo
            else
                low = mid1 + 1;   // a se kam liye → badhao
        }

        return 0;
    }
}
