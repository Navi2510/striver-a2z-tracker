class Solution {
    public int searchInsert(int[] arr, int x) {
        int low = 0, high = arr.length - 1;

        int ans = arr.length;   // Step 1: default n (koi index na mile to)

        while (low <= high) {   // Step 2: binary search
            int mid = low + (high - low) / 2;
            if (arr[mid] >= x) {   // mid condition satisfy karta
                ans = mid;         // candidate save, shayad isse pehle bhi ho
                high = mid - 1;    // left me aur dhoondo
            } else {
                low = mid + 1;   // condition nahi → answer right me
            }
        }

        return ans;   // Step 3
    }
}
