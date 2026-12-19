struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteMiddle(ListNode* head) {
        if (head == nullptr || head->next == nullptr) { delete head; return nullptr; }
        int n = 0;
        for (ListNode* t = head; t; t = t->next) n++;
        ListNode* t = head;
        for (int i = 1; i < n / 2; i++) t = t->next;    // node before index n/2
        ListNode* del = t->next;
        t->next = del->next;
        delete del;
        return head;
    }
};
