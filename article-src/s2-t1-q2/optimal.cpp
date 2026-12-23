class Solution {
public:
    void bubbleSort(vector<int>& arr) {
        int n = arr.size();

        for (int i = n - 1; i >= 1; i--) {   // Step 1: har pass ke baad last wala final, isliye range chhoti
            bool swapped = false;            // is pass me koi swap hua?

            for (int j = 0; j < i; j++) {       // Step 2: neighbours compare karte jao
                if (arr[j] > arr[j + 1]) {      // galat order: 46 > 24
                    swap(arr[j], arr[j + 1]);   // swap → bada right ki taraf
                    swapped = true;             // swap hua
                }
            }

            if (!swapped) break;   // Step 3: poore pass me 0 swap → already sorted → stop
        }
    }
};
