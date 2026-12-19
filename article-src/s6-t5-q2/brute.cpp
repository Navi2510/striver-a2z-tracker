struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;
        int n = 0;
        for (ListNode* t = head; t; t = t->next) n++;
        k %= n;                                   // n rotations change nothing
        for (int r = 0; r < k; r++) {             // rotate by one, k times
            ListNode* t = head;
            while (t->next->next) t = t->next;    // second-last node
            ListNode* last = t->next;
            t->next = nullptr;
            last->next = head;                    // last node moves to the front
            head = last;
        }
        return head;
    }
};
