struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool isPalindrome(ListNode* head) {
        stack<int> st;

        for (ListNode* t = head; t; t = t->next) st.push(t->val);   // Step 1: values stack me
        for (ListNode* t = head; t; t = t->next) {
            if (t->val != st.top()) return false;   // Step 2: stack end se values deta → compare
            st.pop();
        }

        return true;
    }
};
