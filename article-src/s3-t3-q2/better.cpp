class Solution {
public:
    vector<int> majorityElement(vector<int>& nums) {
        int n = nums.size(), mini = n / 3 + 1;   // count exactly mini hote hi n/3 cross
        unordered_map<int, int> freq;
        vector<int> ls;
        for (int x : nums) {
            if (++freq[x] == mini) ls.push_back(x);   // Step 1: count badhao | Step 2: mini pe pahuncha → ek hi baar add
            if (ls.size() == 2) break;                // 2 mil gaye → stop
        }

        sort(ls.begin(), ls.end());
        return ls;
    }
};
