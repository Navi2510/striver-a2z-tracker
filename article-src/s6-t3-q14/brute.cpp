struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverse(ListNode* head) {
        ListNode* prev = nullptr;
        while (head != nullptr) {   // reverse helper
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
        ListNode* temp = head;
        while (temp != nullptr && carry > 0) {
            int sum = temp->val + carry;
            temp->val = sum % 10;   // digit
            carry = sum / 10;       // agla carry
            temp = temp->next;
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
