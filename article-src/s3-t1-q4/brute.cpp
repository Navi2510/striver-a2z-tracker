class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        set<int> st;   // Step 1: set me daalo → unique + sorted
        for (int x : nums) {
            st.insert(x);
        }

        int k = 0;   // Step 2: set ki values wapas front me
        for (int x : st) {
            nums[k++] = x;
        }

        return k;   // unique count
    }
};
