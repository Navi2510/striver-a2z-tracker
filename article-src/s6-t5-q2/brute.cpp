struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;   // 0/1 node
        int n = 0;

        for (ListNode* t = head; t; t = t->next) n++;   // Step 1: length
        k %= n;                                         // n rotations = kuch nahi

        for (int r = 0; r < k; r++) {   // Step 2: k baar ek-ek rotate
            ListNode* t = head;
            while (t->next->next) t = t->next;   // second-last node
            ListNode* last = t->next;
            t->next = nullptr;
            last->next = head;   // last node front pe
            head = last;
        }

        return head;
    }
};
