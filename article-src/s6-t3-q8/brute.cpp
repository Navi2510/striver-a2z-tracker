struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        vector<int> vals;

        // Step 1: odd positions ki values
        for (ListNode* t = head; t; t = t->next ? t->next->next : nullptr) vals.push_back(t->val);
        if (head)
            // even positions ki values
            for (ListNode* t = head->next; t; t = t->next ? t->next->next : nullptr) vals.push_back(t->val);
        ListNode* t = head;

        for (int v : vals) {   // Step 2: usi order me overwrite
            t->val = v;
            t = t->next;
        }

        return head;
    }
};
