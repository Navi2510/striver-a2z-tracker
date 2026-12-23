class Solution {
public:
    int linearSearch(vector<int>& arr, int target) {
        for (int i = 0; i < arr.size(); i++) {   // Step 1: left se ek-ek

            if (arr[i] == target) {   // Step 2: mila → index return
                return i;
            }
        }

        return -1;   // Step 3: kahin nahi mila
    }
};
