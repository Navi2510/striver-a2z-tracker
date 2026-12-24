class Solution {
public:
    // i ko neeche utaaro jab tak bada child usse bada hai
    void heapify(vector<int>& a, int n, int i) {
        while (true) {
            int l = 2 * i + 1, r = 2 * i + 2, big = i;
            if (l < n && a[l] > a[big]) big = l;   // bada child
            if (r < n && a[r] > a[big]) big = r;
            if (big == i) return;   // sahi jagah
            swap(a[i], a[big]);
            i = big;
        }
    }

    vector<int> convertMinToMaxHeap(vector<int> arr) {
        int n = arr.size();

        for (int i = (n - 2) / 2; i >= 0; i--) heapify(arr, n, i);   // Step 1: last parent se root tak heapify
        return arr;
    }
};
