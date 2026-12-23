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

        int low = maxi, high = sum;

        while (low <= high) {   // Step 2: limit pe binary search
            int mid = low + (high - low) / 2;
            if (parts(arr, mid) > k)
                low = mid + 1;   // limit chhoti → parts zyada → bada karo
            else
                high = mid - 1;   // fit → aur chhoti try
        }

        return low;   // Step 3: sabse chhoti limit jo fit
    }
}
