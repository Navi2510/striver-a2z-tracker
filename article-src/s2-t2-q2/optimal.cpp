class Solution {
    void bubble(vector<int>& arr, int n) {
        if (n == 1) return;   // Step 1: base case: ek element → sorted
        bool swapped = false;

        for (int j = 0; j < n - 1; j++) {   // Step 2: ek pass: max ko index n-1 tak le jao
            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);   // galat order → swap
                swapped = true;             // swap hua
            }
        }

        if (!swapped) return;   // koi swap nahi → sorted → stop

        bubble(arr, n - 1);   // Step 3: ab pehle n-1 elements sort karo
    }

public:
    void bubbleSort(vector<int>& arr) {
        if (!arr.empty()) bubble(arr, arr.size());
    }
};
