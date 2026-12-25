struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* mergeKLists(vector<ListNode*>& lists) {
        vector<int> vals;
        for (ListNode* h : lists) {
            ListNode* temp = h;   // Step 1: saari values
            while (temp != nullptr) {
                vals.push_back(temp->val);
                temp = temp->next;
            }
        }

        sort(vals.begin(), vals.end());   // Step 2: sort
        ListNode dummy(-1);
        ListNode* temp = &dummy;

        for (int v : vals) {   // Step 3: nayi list banao
            temp->next = new ListNode(v);
            temp = temp->next;
        }
        return dummy.next;
    }
};
