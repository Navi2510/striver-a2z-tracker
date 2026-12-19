struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int len = 0;
        for (ListNode* t = head; t; t = t->next) len++;
        if (n == len) { ListNode* nh = head->next; delete head; return nh; }   // removing the head
        ListNode* t = head;
        for (int i = 1; i < len - n; i++) t = t->next;  // stop at the node before the target
        ListNode* del = t->next;
        t->next = del->next;
        delete del;
        return head;
    }
};
