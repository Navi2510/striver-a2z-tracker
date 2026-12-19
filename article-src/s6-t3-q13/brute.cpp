struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* getIntersectionNode(ListNode* a, ListNode* b) {
        unordered_set<ListNode*> seen;
        for (ListNode* t = a; t; t = t->next) seen.insert(t);   // all nodes of list A
        for (ListNode* t = b; t; t = t->next)
            if (seen.count(t)) return t;          // first node of B that is also in A
        return nullptr;
    }
};
