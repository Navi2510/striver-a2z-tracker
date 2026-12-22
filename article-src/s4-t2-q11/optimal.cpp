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
        int low = maxi, high = sum;
        while (low <= high) {   // Step 2: limit pe binary search
            int mid = low + (high - low) / 2;
            if (parts(arr, mid) > k) low = mid + 1;   // limit chhoti → parts zyada → bada karo
            else high = mid - 1;   // fit → aur chhoti try
        }
        return low;   // Step 3: sabse chhoti limit jo fit
    }
};
