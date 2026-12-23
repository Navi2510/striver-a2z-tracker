struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverse(ListNode* head) {
        ListNode* prev = nullptr;
        while (head) {   // reverse helper
            ListNode* f = head->next;
            head->next = prev;
            prev = head;
            head = f;
        }

        return prev;
    }

public:
    ListNode* addOne(ListNode* head) {
        head = reverse(head);   // Step 1: reverse → units digit pehle

        int carry = 1;   // Step 2: +1 carry ki tarah
        for (ListNode* t = head; t && carry > 0; t = t->next) {
            int sum = t->val + carry;
            t->val = sum % 10;   // digit
            carry = sum / 10;    // agla carry
        }

        head = reverse(head);

        if (carry > 0) {   // Step 3: (wapas reverse ke baad) carry bacha → naya head (999+1)
            ListNode* n = new ListNode(carry);
            n->next = head;
            head = n;
        }

        return head;
    }
};
