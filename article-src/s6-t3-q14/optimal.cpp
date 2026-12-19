struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // returns the carry produced by this node and everything after it
    int helper(ListNode* t) {
        if (t == nullptr) return 1;               // the +1 enters at the very end
        int carry = helper(t->next);
        int sum = t->val + carry;
        t->val = sum % 10;
        return sum / 10;
    }
public:
    ListNode* addOne(ListNode* head) {
        int carry = helper(head);
        if (carry > 0) {                          // a new leading digit
            ListNode* n = new ListNode(carry);
            n->next = head;
            return n;
        }
        return head;
    }
};
