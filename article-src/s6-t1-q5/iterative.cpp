struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool searchKey(ListNode* head, int key) {
        ListNode* temp = head;

        while (temp != nullptr) {                // Step 1: har node
            if (temp->val == key) return true;   // mila
            temp = temp->next;
        }

        return false;   // Step 2: end tak nahi mila
    }
};
