struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int lengthOfLoop(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;
            fast = fast->next->next;
            if (slow == fast) {                   // inside the loop
                int cnt = 1;
                ListNode* t = slow->next;
                while (t != slow) { cnt++; t = t->next; }   // walk once around
                return cnt;
            }
        }
        return 0;
    }
};
