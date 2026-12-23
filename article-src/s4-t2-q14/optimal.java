class Solution {
    public int kthElement(int[] a, int[] b, int k) {
        int n1 = a.length, n2 = b.length;
        if (n1 > n2) return kthElement(b, a, k);   // chhote array pe search

        int low = Math.max(0, k - n2), high = Math.min(k, n1);   // Step 1: a se kam se kam max(0, k-n2), zyada min(k, n1)
        while (low <= high) {
            int mid1 = (low + high) >> 1;                            // Step 2: a se mid1
            int mid2 = k - mid1;                                     // b se k - mid1
            int l1 = (mid1 > 0) ? a[mid1 - 1] : Integer.MIN_VALUE;   // left side ke border values (khaali ho to -inf)
            int l2 = (mid2 > 0) ? b[mid2 - 1] : Integer.MIN_VALUE;
            int r1 = (mid1 < n1) ? a[mid1] : Integer.MAX_VALUE;   // right side ke border (khaali ho to +inf)
            int r2 = (mid2 < n2) ? b[mid2] : Integer.MAX_VALUE;

            if (l1 <= r2 && l2 <= r1)

                return Math.max(l1, l2);   // Step 3: valid split → left borders ka max = answer
            else if (l1 > r2)
                high = mid1 - 1;   // a se zyada liye → kam karo
            else
                low = mid1 + 1;   // a se kam liye → badhao
        }

        return 0;
    }
}
