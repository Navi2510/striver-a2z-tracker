class Solution {
public:
    void bubbleSort(vector<int>& arr) {
        int n = arr.size();
        for (int i = n - 1; i >= 1; i--) {        // arr[i+1..n-1] is already in place
            for (int j = 0; j < i; j++) {
                if (arr[j] > arr[j + 1]) {        // neighbours out of order
                    swap(arr[j], arr[j + 1]);
                }
            }
        }
    }
};
