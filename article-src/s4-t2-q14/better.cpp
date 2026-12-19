class Solution {
public:
    int kthElement(vector<int>& a, vector<int>& b, int k) {
        int n1 = a.size(), n2 = b.size();
        int i = 0, j = 0, cnt = 0;
        while (i < n1 || j < n2) {
            int v;
            if (j == n2 || (i < n1 && a[i] <= b[j])) v = a[i++];
            else v = b[j++];
            cnt++;
            if (cnt == k) return v;                   // k-th smallest reached
        }
        return -1;
    }
};
