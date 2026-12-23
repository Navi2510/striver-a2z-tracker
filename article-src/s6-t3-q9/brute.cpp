struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int len = 0;

        for (ListNode* t = head; t; t = t->next) len++;   // Step 1: length
        if (n == len) {                                   // head hi target
            ListNode* nh = head->next;
            delete head;
            return nh;
        }

        ListNode* t = head;

        for (int i = 1; i < len - n; i++) t = t->next;   // Step 2: target se pehle wale node tak
        ListNode* del = t->next;

        t->next = del->next;   // Step 3: target skip
        delete del;
        return head;
    }
};
