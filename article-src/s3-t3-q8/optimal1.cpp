class Solution {
public:
    void mergeArrays(vector<long long>& a, vector<long long>& b) {
        int n = a.size(), m = b.size();

        int left = n - 1, right = 0;   // Step 1: a ka end, b ka start
        while (left >= 0 && right < m) {
            if (a[left] > b[right]) {      // a ka bada b ke chhote se bada → galat array me
                swap(a[left], b[right]);   // swap: 10 ↔ 2
                left--;
                right++;
            } else break;   // baaki sab sahi array me
        }

        sort(a.begin(), a.end());   // Step 2: dono ko alag sort
        sort(b.begin(), b.end());
    }
};
