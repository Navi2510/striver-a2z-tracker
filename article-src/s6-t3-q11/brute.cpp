struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* sortList(ListNode* head) {
        vector<int> vals;
        for (ListNode* t = head; t; t = t->next) vals.push_back(t->val);   // Step 1: values copy
        sort(vals.begin(), vals.end());   // Step 2: sort
        ListNode* t = head;
        for (int v : vals) { t->val = v; t = t->next; }   // Step 3: wapas likho
        return head;
    }
};
