struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteMiddle(ListNode* head) {
        if (head == nullptr || head->next == nullptr) { delete head; return nullptr; }
        ListNode* slow = head;
        ListNode* fast = head->next->next;        // fast starts 2 ahead -> slow stops one early
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* del = slow->next;               // slow is just before the middle
        slow->next = del->next;
        delete del;
        return head;
    }
};
