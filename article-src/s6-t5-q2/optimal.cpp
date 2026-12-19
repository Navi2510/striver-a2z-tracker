struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr || k == 0) return head;
        int len = 1;
        ListNode* tail = head;
        while (tail->next) { tail = tail->next; len++; }
        k %= len;
        if (k == 0) return head;
        tail->next = head;                        // make it a circle
        ListNode* newTail = head;
        for (int i = 1; i < len - k; i++) newTail = newTail->next;   // (len - k)-th node
        ListNode* newHead = newTail->next;
        newTail->next = nullptr;                  // break the circle
        return newHead;
    }
};
