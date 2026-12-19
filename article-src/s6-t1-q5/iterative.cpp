struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool searchKey(ListNode* head, int key) {
        ListNode* temp = head;
        while (temp != nullptr) {
            if (temp->val == key) return true;    // found
            temp = temp->next;
        }
        return false;
    }
};
