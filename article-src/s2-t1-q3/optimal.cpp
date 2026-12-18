class Solution {
public:
    void insertionSort(vector<int>& arr) {
        int n = arr.size();
        for (int i = 1; i < n; i++) {             // arr[0..i-1] is sorted
            int j = i;
            while (j > 0 && arr[j - 1] > arr[j]) {   // move arr[i] left to its place
                swap(arr[j - 1], arr[j]);
                j--;
            }
        }
    }
};
