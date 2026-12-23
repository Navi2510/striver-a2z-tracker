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

        ListNode* slow = head;

        ListNode* fast = head->next->next;   // Step 1: fast 2 aage → slow ek pehle rukega

        while (fast != nullptr && fast->next != nullptr) {   // Step 2: slow 1, fast 2
            slow = slow->next;
            fast = fast->next->next;
        }

        ListNode* del = slow->next;

        slow->next = del->next;   // Step 3: middle skip
        delete del;
        return head;
    }
};
