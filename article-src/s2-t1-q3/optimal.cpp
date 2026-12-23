class Solution {
public:
    void insertionSort(vector<int>& arr) {
        int n = arr.size();

        for (int i = 1; i < n; i++) {   // Step 1: arr[0..i-1] sorted hai, ab arr[i] lagana hai
            int j = i;                  // j = naya patta

            while (j > 0 && arr[j - 1] > arr[j]) {   // Step 2: left wala bada hai → aur left khiskao
                swap(arr[j - 1], arr[j]);            // swap: 24 ko 46 se pehle

                j--;   // Step 3: ek kadam left
            }
        }
    }
};
