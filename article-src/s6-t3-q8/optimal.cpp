struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;
        ListNode* odd = head;
        ListNode* even = head->next;
        ListNode* evenHead = head->next;
        while (even != nullptr && even->next != nullptr) {
            odd->next = odd->next->next;          // link odd to the next odd
            even->next = even->next->next;        // link even to the next even
            odd = odd->next;
            even = even->next;
        }
        odd->next = evenHead;                     // odd list followed by even list
        return head;
    }
};
