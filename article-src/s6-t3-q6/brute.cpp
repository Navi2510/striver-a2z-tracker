struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int lengthOfLoop(ListNode* head) {
        unordered_map<ListNode*, int> firstSeen;   // node → pehli baar kis step pe
        int timer = 1;
        for (ListNode* t = head; t; t = t->next, timer++) {
            if (firstSeen.count(t)) return timer - firstSeen[t];   // Step 1: dobara mila → steps ka farak = loop length
            firstSeen[t] = timer;                                  // pehli baar → step save
        }

        return 0;
    }
};
