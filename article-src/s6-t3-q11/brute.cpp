struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* sortList(ListNode* head) {
        vector<int> vals;

        // Step 1: values copy
        ListNode* temp = head;
        while (temp != nullptr) {
            vals.push_back(temp->val);
            temp = temp->next;
        }

        sort(vals.begin(), vals.end());   // Step 2: sort
        temp = head;

        for (int v : vals) {   // Step 3: wapas likho
            temp->val = v;
            temp = temp->next;
        }

        return head;
    }
};
