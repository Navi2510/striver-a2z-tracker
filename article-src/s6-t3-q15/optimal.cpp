struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* addTwoNumbers(ListNode* l1, ListNode* l2) {
        ListNode dummy(-1);   // Step 1: dummy head
        ListNode* cur = &dummy;
        int carry = 0;

        while (l1 != nullptr || l2 != nullptr || carry) {   // Step 2: koi list ya carry bacha ho
            int sum = carry;          // pichhla carry
            if (l1 != nullptr) {                 // l1 ka digit (ho to)
                sum += l1->val;
                l1 = l1->next;
            }

            if (l2 != nullptr) {
                sum += l2->val;
                l2 = l2->next;
            }

            cur->next = new ListNode(sum % 10);   // Step 3: is jagah ka digit
            cur = cur->next;
            carry = sum / 10;   // agla carry
        }

        return dummy.next;   // Step 4
    }
};
