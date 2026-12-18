class Solution {
    int partition(vector<int>& arr, int low, int high) {
        int pivot = arr[low];                     // first element as pivot
        int i = low, j = high;
        while (i < j) {
            while (i <= high - 1 && arr[i] <= pivot) i++;   // find something > pivot
            while (j >= low + 1 && arr[j] > pivot) j--;     // find something <= pivot
            if (i < j) swap(arr[i], arr[j]);
        }
        swap(arr[low], arr[j]);                   // pivot to its final place
        return j;
    }

    void qs(vector<int>& arr, int low, int high) {
        if (low < high) {
            int p = partition(arr, low, high);
            qs(arr, low, p - 1);                  // left of pivot
            qs(arr, p + 1, high);                 // right of pivot
        }
    }
public:
    void quickSort(vector<int>& arr) {
        qs(arr, 0, (int)arr.size() - 1);
    }
};
