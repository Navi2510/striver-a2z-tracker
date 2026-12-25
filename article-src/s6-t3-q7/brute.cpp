struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool isPalindrome(ListNode* head) {
        stack<int> st;

        ListNode* temp = head;   // Step 1: values stack me
        while (temp != nullptr) {
            st.push(temp->val);
            temp = temp->next;
        }
        temp = head;
        while (temp != nullptr) {
            if (temp->val != st.top()) return false;   // Step 2: stack end se values deta → compare
            st.pop();
            temp = temp->next;
        }

        return true;
    }
};
