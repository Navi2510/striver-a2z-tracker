struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteMiddle(ListNode* head) {
        if (head == nullptr || head->next == nullptr) {   // ek node → khaali
            delete head;
            return nullptr;
        }

        int n = 0;

        for (ListNode* t = head; t; t = t->next) n++;   // Step 1: length
        ListNode* t = head;

        for (int i = 1; i < n / 2; i++) t = t->next;   // Step 2: middle se pehle wala
        ListNode* del = t->next;

        t->next = del->next;   // Step 3: middle skip
        delete del;
        return head;
    }
};
