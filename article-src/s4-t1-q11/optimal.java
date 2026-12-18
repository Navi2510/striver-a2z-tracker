class Solution {
    public int findKRotation(int[] arr) {
        int low = 0, high = arr.length - 1, ans = Integer.MAX_VALUE, index = -1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (arr[low] <= arr[high]) {                      // sorted range
                if (arr[low] < ans) { ans = arr[low]; index = low; }
                break;
            }
            if (arr[low] <= arr[mid]) {                       // left half sorted
                if (arr[low] < ans) { ans = arr[low]; index = low; }
                low = mid + 1;
            } else {                                          // right half sorted
                if (arr[mid] < ans) { ans = arr[mid]; index = mid; }
                high = mid - 1;
            }
        }
        return index;                                         // rotations = index of the minimum
    }
}
