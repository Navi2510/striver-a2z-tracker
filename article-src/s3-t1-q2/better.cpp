class Solution {
public:
    int secondLargestElement(vector<int>& arr) {
        // pass 1: find the largest
        int largest = arr[0];
        for (int i = 1; i < arr.size(); i++) {
            if (arr[i] > largest) largest = arr[i];
        }
        // pass 2: biggest value that is strictly smaller than largest
        int second = -1;
        for (int i = 0; i < arr.size(); i++) {
            if (arr[i] > second && arr[i] != largest) {
                second = arr[i];
            }
        }
        return second;
    }
};
