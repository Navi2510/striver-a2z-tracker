struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* sort012(ListNode* head) {
        int cnt[3] = {0, 0, 0};
        for (ListNode* t = head; t; t = t->next) cnt[t->val]++;   // count 0s, 1s, 2s
        ListNode* t = head;
        for (int v = 0; v < 3; v++)
            for (int k = 0; k < cnt[v]; k++) { t->val = v; t = t->next; }   // overwrite values
        return head;
    }
};
