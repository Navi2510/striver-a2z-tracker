class Solution {
    long long& at(vector<long long>& a, vector<long long>& b, int i) {
        return i < (int)a.size() ? a[i] : b[i - a.size()];   // i >= n matlab b[i - n] (dono ek array jaise)
    }

public:
    void mergeArrays(vector<long long>& a, vector<long long>& b) {
        int len = a.size() + b.size();

        int gap = (len / 2) + (len % 2);   // Step 1: gap = ceil(len / 2)
        while (gap > 0) {
            int left = 0, right = left + gap;

            while (right < len) {   // Step 2: gap door wale pairs compare
                // galat order → swap
                if (at(a, b, left) > at(a, b, right)) swap(at(a, b, left), at(a, b, right));
                left++;
                right++;
            }

            if (gap == 1) break;   // gap 1 wala pass last tha

            gap = (gap / 2) + (gap % 2);   // Step 3: gap = ceil(gap / 2)
        }
    }
};
