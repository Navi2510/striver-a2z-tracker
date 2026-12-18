class Solution {
public:
    int majorityElement(vector<int>& nums) {
        int cnt = 0, el = 0;
        for (int x : nums) {
            if (cnt == 0) {                                 // start a new candidate
                el = x;
                cnt = 1;
            } else if (x == el) cnt++;                      // a vote for
            else cnt--;                                     // a vote against
        }
        // the problem guarantees a majority exists; otherwise verify el by counting
        return el;
    }
};
