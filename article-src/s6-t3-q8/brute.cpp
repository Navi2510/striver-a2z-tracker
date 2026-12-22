struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        vector<int> vals;
        for (ListNode* t = head; t; t = t->next ? t->next->next : nullptr) vals.push_back(t->val);   // Step 1: odd positions ki values
        if (head)
            for (ListNode* t = head->next; t; t = t->next ? t->next->next : nullptr) vals.push_back(t->val);   // even positions ki values
        ListNode* t = head;
        for (int v : vals) { t->val = v; t = t->next; }   // Step 2: usi order me overwrite
        return head;
    }
};
