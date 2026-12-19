struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool isPalindrome(ListNode* head) {
        stack<int> st;
        for (ListNode* t = head; t; t = t->next) st.push(t->val);
        for (ListNode* t = head; t; t = t->next) {
            if (t->val != st.top()) return false; // stack gives values from the end
            st.pop();
        }
        return true;
    }
};
