class Solution {
    private int parts(int[] arr, int maxSum) {
        int cnt = 1;
        long cur = 0;
        for (int v : arr) {
            if (cur + v <= maxSum)
                cur += v;   // limit ke andar → isi part me
            else {          // limit cross → naya part
                cnt++;
                cur = v;
            }
        }

        return cnt;
    }

    public int findPages(int[] arr, int k) {
        if (k > arr.length) return -1;   // har student ko book chahiye
        int maxi = 0, sum = 0;

        for (int v : arr) {   // Step 1: range: max element .. total
            maxi = Math.max(maxi, v);
            sum += v;
        }

        for (int x = maxi; x <= sum; x++) {     // Step 2: har limit try
            if (parts(arr, x) <= k) return x;   // pehli limit jisme k parts kaafi
        }

        return maxi;
    }
}
