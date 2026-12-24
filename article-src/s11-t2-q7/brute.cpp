class Solution {
public:
    bool isNStraightHand(vector<int> hand, int groupSize) {
        if (hand.size() % groupSize != 0) return false;   // barabar groups ban hi nahi sakte

        sort(hand.begin(), hand.end());   // Step 1: sort
        while (!hand.empty()) {
            int start = hand[0];   // Step 2: sabse chhota card se group shuru
            hand.erase(hand.begin());
            for (int v = start + 1; v < start + groupSize; v++) {
                auto it = find(hand.begin(), hand.end(), v);   // Step 3: agla consecutive card dhoondo
                if (it == hand.end()) return false;            // nahi mila → group nahi banega
                hand.erase(it);
            }
        }
        return true;
    }
};
