class Solution {
public:
    int secondLargestElement(vector<int>& arr) {
        int largest = arr[0];
        int second = -1;
        for (int i = 1; i < arr.size(); i++) {
            if (arr[i] > largest) {
                second = largest;         // old champion drops to second
                largest = arr[i];
            } else if (arr[i] < largest && arr[i] > second) {
                second = arr[i];          // fits between second and largest
            }
        }
        return second;
    }
};
