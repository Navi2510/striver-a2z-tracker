struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool hasCycle(ListNode* head) {
        ListNode* slow = head;   // Step 1: dono head pe
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;   // slow 1, fast 2 step
            fast = fast->next->next;

            if (slow == fast) return true;   // Step 2: mile → loop
        }

        return false;   // fast end pe → loop nahi
    }
};
