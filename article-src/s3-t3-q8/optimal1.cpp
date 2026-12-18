class Solution {
public:
    void mergeArrays(vector<long long>& a, vector<long long>& b) {
        int n = a.size(), m = b.size();
        int left = n - 1, right = 0;
        while (left >= 0 && right < m) {
            if (a[left] > b[right]) {                     // a's big one belongs in b
                swap(a[left], b[right]);
                left--;
                right++;
            } else break;                                 // everything is in its correct array
        }
        sort(a.begin(), a.end());
        sort(b.begin(), b.end());
    }
};
