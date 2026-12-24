class Solution {
public:
    bool isNStraightHand(vector<int> hand, int groupSize) {
        if (hand.size() % groupSize != 0) return false;
        map<int, int> cnt;   // sorted map: card → count

        for (int x : hand) cnt[x]++;   // Step 1: count
        while (!cnt.empty()) {
            int start = cnt.begin()->first;   // Step 2: sabse chhota card hamesha group ka start
            for (int v = start; v < start + groupSize; v++) {
                auto it = cnt.find(v);

                if (it == cnt.end()) return false;      // Step 3: start..start+k-1 me koi missing → false
                if (--it->second == 0) cnt.erase(it);   // count khatam → hatao
            }
        }
        return true;
    }
};
