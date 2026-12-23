struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool hasCycle(ListNode* head) {
        unordered_set<ListNode*> seen;   // node references store (values nahi)
        for (ListNode* t = head; t; t = t->next) {
            if (seen.count(t)) return true;   // Step 1: ye node pehle dekha → loop

            seen.insert(t);   // Step 2: mark karo
        }

        return false;   // null aaya → loop nahi
    }
};
