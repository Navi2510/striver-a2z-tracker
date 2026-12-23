struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* getIntersectionNode(ListNode* a, ListNode* b) {
        unordered_set<ListNode*> seen;

        for (ListNode* t = a; t; t = t->next) seen.insert(t);   // Step 1: A ke saare nodes set me
        for (ListNode* t = b; t; t = t->next)

            if (seen.count(t)) return t;   // Step 2: B ka pehla node jo set me ho
        return nullptr;
    }
};
