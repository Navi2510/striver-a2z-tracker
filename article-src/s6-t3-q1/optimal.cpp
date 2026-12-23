struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* middleNode(ListNode* head) {
        ListNode* slow = head;   // Step 1: dono head pe
        ListNode* fast = head;

        while (fast != nullptr && fast->next != nullptr) {   // Step 2: fast end tak
            slow = slow->next;                               // slow 1 step
            fast = fast->next->next;                         // fast 2 step
        }

        return slow;   // Step 3: fast end pe → slow beech me
    }
};
