struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* sortList(ListNode* head) {
        vector<int> vals;
        for (ListNode* t = head; t; t = t->next) vals.push_back(t->val);
        sort(vals.begin(), vals.end());
        ListNode* t = head;
        for (int v : vals) { t->val = v; t = t->next; }   // write sorted values back
        return head;
    }
};
