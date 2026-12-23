class Solution {
    void insert(vector<int>& arr, int i, int n) {
        if (i == n) return;   // Step 1: base case: saare elements lag gaye
        int j = i;

        while (j > 0 && arr[j - 1] > arr[j]) {   // Step 2: arr[i] ko left khiskao jab tak left wala bada
            swap(arr[j - 1], arr[j]);            // swap
            j--;
        }

        insert(arr, i + 1, n);   // Step 3: agla element agli call me
    }

public:
    void insertionSort(vector<int>& arr) {
        insert(arr, 0, arr.size());
    }
};
