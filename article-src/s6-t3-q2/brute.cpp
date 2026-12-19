struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        stack<int> st;
        for (ListNode* t = head; t; t = t->next) st.push(t->val);        // push all values
        for (ListNode* t = head; t; t = t->next) { t->val = st.top(); st.pop(); }   // write back reversed
        return head;
    }
};
