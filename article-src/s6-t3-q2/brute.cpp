struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        stack<int> st;

        for (ListNode* t = head; t; t = t->next) st.push(t->val);   // Step 1: saari values stack me

        for (ListNode* t = head; t; t = t->next) {   // Step 2: ulti values wapas likho
            t->val = st.top();
            st.pop();
        }

        return head;
    }
};
