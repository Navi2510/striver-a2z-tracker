class Solution {
    void bubble(vector<int>& arr, int n) {
        if (n == 1) return;                       // one element left: sorted
        bool swapped = false;
        for (int j = 0; j < n - 1; j++) {         // one pass pushes the max to index n-1
            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) return;                     // already sorted
        bubble(arr, n - 1);                       // sort the first n-1
    }
public:
    void bubbleSort(vector<int>& arr) {
        if (!arr.empty()) bubble(arr, arr.size());
    }
};
