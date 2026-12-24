class Solution {
public:
    // har node ke liye: wo apne subtree ke har node se chhota/equal hona chahiye
    bool ok(vector<int>& arr, int i, int root) {
        if (i >= (int)arr.size()) return true;
        if (arr[i] < arr[root]) return false;   // subtree me root se chhota mila
        return ok(arr, 2 * i + 1, root) && ok(arr, 2 * i + 2, root);
    }

    bool isMinHeap(vector<int> arr) {
        for (int i = 0; i < (int)arr.size(); i++) {   // Step 1: har node ko root maan ke

            if (!ok(arr, 2 * i + 1, i) || !ok(arr, 2 * i + 2, i)) return false;   // Step 2: poora subtree check
        }
        return true;
    }
};
