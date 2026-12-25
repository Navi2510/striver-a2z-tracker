struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        stack<int> st;

        ListNode* temp = head;   // Step 1: saari values stack me
        while (temp != nullptr) {
            st.push(temp->val);
            temp = temp->next;
        }

        temp = head;   // Step 2: ulti values wapas likho
        while (temp != nullptr) {
            temp->val = st.top();
            st.pop();
            temp = temp->next;
        }

        return head;
    }
};
