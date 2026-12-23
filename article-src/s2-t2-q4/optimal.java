class Solution {
    private int partition(int[] arr, int low, int high) {
        int pivot = arr[low];    // partition Step 1: pehla element pivot (13)
        int i = low, j = high;   // i left se, j right se
        while (i < j) {
            while (i <= high - 1 && arr[i] <= pivot) i++;   // i: pivot se bada dhoondo (46)
            while (j >= low + 1 && arr[j] > pivot) j--;     // j: pivot se chhota/equal dhoondo (9)
            if (i < j) {                                    // galat side wale dono swap
                int t = arr[i];
                arr[i] = arr[j];
                arr[j] = t;
            }
        }

        int t = arr[low];   // Step 2: pivot ko j pe → apni final jagah
        arr[low] = arr[j];
        arr[j] = t;
        return j;
    }

    private void qs(int[] arr, int low, int high) {
        if (low < high) {   // 2+ elements ho tabhi

            int p = partition(arr, low, high);   // Step 3: pivot fix, uska index p
            qs(arr, low, p - 1);                 // pivot ke left wale sort
            qs(arr, p + 1, high);                // pivot ke right wale sort
        }
    }

    public void quickSort(int[] arr) {
        qs(arr, 0, arr.length - 1);
    }
}
