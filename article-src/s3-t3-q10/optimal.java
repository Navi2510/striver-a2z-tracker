import java.util.ArrayList;

class Solution {
    private long merge(int[] arr, int low, int mid, int high) {
        ArrayList<Integer> temp = new ArrayList<>();
        int left = low, right = mid + 1;
        long cnt = 0;
        while (left <= mid && right <= high) {
            if (arr[left] <= arr[right])
                temp.add(arr[left++]);   // merge: left chhota → koi pair nahi
            else {
                cnt += (mid - left + 1);   // left[left..mid] sab arr[right] se bade → ek saath count
                temp.add(arr[right++]);
            }
        }
        while (left <= mid) temp.add(arr[left++]);
        while (right <= high) temp.add(arr[right++]);
        for (int i = low; i <= high; i++) arr[i] = temp.get(i - low);
        return cnt;
    }

    private long mergeSort(int[] arr, int low, int high) {
        if (low >= high) return 0;   // Step 1: base case: 1 element → 0
        int mid = (low + high) / 2;

        long cnt = mergeSort(arr, low, mid);    // Step 2: left half ke andar ke inversions
        cnt += mergeSort(arr, mid + 1, high);   // right half ke andar ke

        cnt += merge(arr, low, mid, high);   // Step 3: dono halves ke beech ke (merge karte waqt)
        return cnt;
    }

    public long numberOfInversions(int[] a) {
        return mergeSort(a.clone(), 0, a.length - 1);   // copy pe kaam, input disturb na ho
    }
}
