class Solution {
public:
    int kthElement(vector<int>& a, vector<int>& b, int k) {
        int n1 = a.size(), n2 = b.size();
        if (n1 > n2) return kthElement(b, a, k);   // chhote array pe search

        int low = max(0, k - n2), high = min(k, n1);   // Step 1: a se kam se kam max(0, k-n2), zyada min(k, n1)
        while (low <= high) {
            int mid1 = (low + high) >> 1;                  // Step 2: a se mid1
            int mid2 = k - mid1;                           // b se k - mid1
            int l1 = (mid1 > 0) ? a[mid1 - 1] : INT_MIN;   // left side ke border values (khaali ho to -inf)
            int l2 = (mid2 > 0) ? b[mid2 - 1] : INT_MIN;
            int r1 = (mid1 < n1) ? a[mid1] : INT_MAX;   // right side ke border (khaali ho to +inf)
            int r2 = (mid2 < n2) ? b[mid2] : INT_MAX;

            if (l1 <= r2 && l2 <= r1)

                return max(l1, l2);   // Step 3: valid split → left borders ka max = answer
            else if (l1 > r2)
                high = mid1 - 1;   // a se zyada liye → kam karo
            else
                low = mid1 + 1;   // a se kam liye → badhao
        }

        return 0;
    }
};
