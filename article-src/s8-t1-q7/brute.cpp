class Solution {
public:
    vector<int> swap(int a, int b) {
        int temp = a;                              // keep a safe
        a = b;
        b = temp;
        return {a, b};
    }
};
