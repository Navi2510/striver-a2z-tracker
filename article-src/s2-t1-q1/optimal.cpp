class Solution {
public:
    void selectionSort(vector<int>& arr) {
        int n = arr.size();
        for (int i = 0; i < n - 1; i++) {
            int mini = i;                         // index of the smallest in arr[i..n-1]
            for (int j = i + 1; j < n; j++) {
                if (arr[j] < arr[mini]) mini = j;
            }
            swap(arr[i], arr[mini]);              // put it at position i
        }
    }
};
