class Solution {
    // treat a and b as one array of length n + m; index i >= n means b[i - n]
    long long& at(vector<long long>& a, vector<long long>& b, int i) {
        return i < (int)a.size() ? a[i] : b[i - a.size()];
    }
public:
    void mergeArrays(vector<long long>& a, vector<long long>& b) {
        int len = a.size() + b.size();
        int gap = (len / 2) + (len % 2);                  // ceil(len / 2)
        while (gap > 0) {
            int left = 0, right = left + gap;
            while (right < len) {
                if (at(a, b, left) > at(a, b, right)) swap(at(a, b, left), at(a, b, right));
                left++;
                right++;
            }
            if (gap == 1) break;                          // the gap-1 pass was the last one
            gap = (gap / 2) + (gap % 2);                  // ceil(gap / 2)
        }
    }
};
