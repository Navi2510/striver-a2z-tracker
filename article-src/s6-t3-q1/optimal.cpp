struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* middleNode(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;                    // 1 step
            fast = fast->next->next;              // 2 steps
        }
        return slow;                              // fast reached the end -> slow is in the middle
    }
};
