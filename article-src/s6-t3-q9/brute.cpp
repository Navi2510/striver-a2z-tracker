struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        int len = 0;

        ListNode* temp = head;   // Step 1: length
        while (temp != nullptr) {
            len++;
            temp = temp->next;
        }
        if (n == len) {   // head hi target
            ListNode* nh = head->next;
            delete head;
            return nh;
        }

        temp = head;

        int cnt = 1;   // Step 2: target se pehle wale node tak
        while (cnt < len - n) {
            temp = temp->next;
            cnt++;
        }
        ListNode* del = temp->next;

        temp->next = del->next;   // Step 3: target skip
        delete del;
        return head;
    }
};
