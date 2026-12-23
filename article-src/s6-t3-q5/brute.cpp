struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* detectCycle(ListNode* head) {
        unordered_set<ListNode*> seen;
        for (ListNode* t = head; t; t = t->next) {
            if (seen.count(t)) return t;   // Step 1: pehla node jo dobara dikhe = start
            seen.insert(t);                // mark
        }

        return nullptr;
    }
};
