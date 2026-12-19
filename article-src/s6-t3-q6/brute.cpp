struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int lengthOfLoop(ListNode* head) {
        unordered_map<ListNode*, int> firstSeen;  // node -> step when first visited
        int timer = 1;
        for (ListNode* t = head; t; t = t->next, timer++) {
            if (firstSeen.count(t)) return timer - firstSeen[t];   // steps between visits
            firstSeen[t] = timer;
        }
        return 0;
    }
};
