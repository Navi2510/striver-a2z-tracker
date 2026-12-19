struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool hasCycle(ListNode* head) {
        unordered_set<ListNode*> seen;            // stores node addresses, not values
        for (ListNode* t = head; t; t = t->next) {
            if (seen.count(t)) return true;       // visited this node before -> loop
            seen.insert(t);
        }
        return false;                             // reached null -> no loop
    }
};
