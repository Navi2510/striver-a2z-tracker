import java.util.ArrayList;

class Solution {
    private void merge(int[] arr, int low, int mid, int high) {
        ArrayList<Integer> temp = new ArrayList<>();
        int left = low, right = mid + 1;
        while (left <= mid && right <= high) {    // pick the smaller head
            if (arr[left] <= arr[right]) temp.add(arr[left++]);
            else temp.add(arr[right++]);
        }
        while (left <= mid) temp.add(arr[left++]);
        while (right <= high) temp.add(arr[right++]);
        for (int i = low; i <= high; i++) {
            arr[i] = temp.get(i - low);           // copy back
        }
    }

    private void sort(int[] arr, int low, int high) {
        if (low >= high) return;                  // 0 or 1 element: sorted
        int mid = (low + high) / 2;
        sort(arr, low, mid);                      // sort left half
        sort(arr, mid + 1, high);                 // sort right half
        merge(arr, low, mid, high);               // merge the two sorted halves
    }

    public void mergeSort(int[] arr) {
        sort(arr, 0, arr.length - 1);
    }
}
