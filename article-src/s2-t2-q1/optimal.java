import java.util.ArrayList;

class Solution {
    private void merge(int[] arr, int low, int mid, int high) {
        ArrayList<Integer> temp = new ArrayList<>();
        int left = low, right = mid + 1;         // merge: left half ka start, right half ka start
        while (left <= mid && right <= high) {   // dono halves me element bache
            if (arr[left] <= arr[right])
                temp.add(arr[left++]);   // chhota front temp me (13 vs 9 → 9)
            else
                temp.add(arr[right++]);
        }
        while (left <= mid) temp.add(arr[left++]);      // left half me bacha → seedha copy
        while (right <= high) temp.add(arr[right++]);   // right half me bacha → copy
        for (int i = low; i <= high; i++) {
            arr[i] = temp.get(i - low);   // temp ko wapas arr[low..high] me
        }
    }

    private void sort(int[] arr, int low, int high) {
        if (low >= high) return;   // Step 1: base case: 0/1 element → sorted

        int mid = (low + high) / 2;   // Step 2: beech se todo
        sort(arr, low, mid);          // left half sort
        sort(arr, mid + 1, high);     // right half sort

        merge(arr, low, mid, high);   // Step 3: dono sorted halves merge
    }

    public void mergeSort(int[] arr) {
        sort(arr, 0, arr.length - 1);
    }
}
