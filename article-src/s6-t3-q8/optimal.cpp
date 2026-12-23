struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;   // 0/1 node → same

        ListNode* odd = head;   // Step 1: odd, even aur even list ka head save
        ListNode* even = head->next;
        ListNode* evenHead = head->next;

        while (even != nullptr && even->next != nullptr) {   // Step 2: relink
            odd->next = odd->next->next;                     // odd → agla odd
            even->next = even->next->next;                   // even → agla even
            odd = odd->next;
            even = even->next;
        }

        odd->next = evenHead;   // Step 3: odd list ke baad even list
        return head;
    }
};
