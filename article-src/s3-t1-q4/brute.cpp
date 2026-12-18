class Solution {
public:
    int removeDuplicates(vector<int>& nums) {
        set<int> st;                      // unique + sorted
        for (int x : nums) {
            st.insert(x);
        }
        int k = 0;
        for (int x : st) {                // write uniques back to the front
            nums[k++] = x;
        }
        return k;
    }
};
