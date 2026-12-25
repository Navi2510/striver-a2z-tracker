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

        ListNode* temp = head;   // Step 1: length
        while (temp != nullptr) {
            n++;
            temp = temp->next;
        }
        temp = head;

        int cnt = 1;   // Step 2: middle se pehle wala
        while (cnt < n / 2) {
            temp = temp->next;
            cnt++;
        }
        ListNode* del = temp->next;

        temp->next = del->next;   // Step 3: middle skip
        delete del;
        return head;
    }
};
