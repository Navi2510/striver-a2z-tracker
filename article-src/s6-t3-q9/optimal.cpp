struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* removeNthFromEnd(ListNode* head, int n) {
        ListNode* fast = head;
        ListNode* slow = head;

        for (int i = 0; i < n; i++) fast = fast->next;   // Step 1: fast ko n aage
        if (fast == nullptr) {                           // n == length → head hatao
            ListNode* nh = head->next;
            delete head;
            return nh;
        }

        while (fast->next != nullptr) {   // Step 2: dono saath, fast last node tak
            fast = fast->next;
            slow = slow->next;
        }

        ListNode* del = slow->next;

        slow->next = del->next;   // Step 3: slow target se pehle → skip
        delete del;
        return head;
    }
};
