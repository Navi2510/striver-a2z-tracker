class Solution {
    bool bs(vector<int>& row, int target) {
        int low = 0, high = (int)row.size() - 1;
        while (low <= high) {
            int mid = low + (high - low) / 2;
            if (row[mid] == target) return true;   // row me binary search
            if (row[mid] < target)
                low = mid + 1;
            else
                high = mid - 1;
        }

        return false;
    }

public:
    bool searchMatrix(vector<vector<int>>& matrix, int target) {
        for (auto& row : matrix) {
            if (bs(row, target)) return true;   // Step 1: har row sorted → har row me search
        }

        return false;
    }
};
