struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* mergeKLists(vector<ListNode*>& lists) {
        vector<int> vals;
        for (ListNode* h : lists)

            for (ListNode* t = h; t; t = t->next) vals.push_back(t->val);   // Step 1: saari values

        sort(vals.begin(), vals.end());   // Step 2: sort
        ListNode dummy(-1);
        ListNode* t = &dummy;

        for (int v : vals) {   // Step 3: nayi list banao
            t->next = new ListNode(v);
            t = t->next;
        }
        return dummy.next;
    }
};
