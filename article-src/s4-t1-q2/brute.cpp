class Solution {
public:
    int lowerBound(vector<int>& arr, int x) {
        for (int i = 0; i < arr.size(); i++) {   // Step 1: left se scan
            if (arr[i] >= x) return i;           // pehla index jo condition satisfy kare
        }

        return arr.size();   // koi nahi → n
    }
};
