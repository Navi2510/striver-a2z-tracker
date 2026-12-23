class Solution {
public:
    int secondLargestElement(vector<int>& arr) {
        int largest = arr[0];   // Step 1: do box: largest aur second
        int second = -1;

        for (int i = 1; i < arr.size(); i++) {   // Step 2: ek hi pass
            if (arr[i] > largest) {              // naya champion (35)
                second = largest;                // purana largest second ban gaya (12)
                largest = arr[i];
            } else if (arr[i] < largest && arr[i] > second) {   // beech me fit (34): 12 < 34 < 35
                second = arr[i];
            }
        }

        return second;   // Step 3
    }
};
