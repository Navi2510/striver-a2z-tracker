class Solution {
public:
    int count(vector<int>& arr, int x) {
        int cnt = 0;
        for (int v : arr)
            if (v == x) cnt++;   // har x gino
        return cnt;
    }
};
