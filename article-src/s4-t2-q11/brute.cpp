class Solution {
    int parts(vector<int>& arr, int maxSum) {
        int cnt = 1;
        long long cur = 0;
        for (int v : arr) {
            if (cur + v <= maxSum) cur += v;   // limit ke andar → isi part me
            else { cnt++; cur = v; }   // limit cross → naya part
        }
        return cnt;
    }
public:
    int minTime(vector<int>& arr, int k) {

        int maxi = 0, sum = 0;
        for (int v : arr) { maxi = max(maxi, v); sum += v; }   // Step 1: range: max element .. total
        for (int x = maxi; x <= sum; x++) {   // Step 2: har limit try
            if (parts(arr, x) <= k) return x;   // pehli limit jisme k parts kaafi
        }
        return maxi;
    }
};
