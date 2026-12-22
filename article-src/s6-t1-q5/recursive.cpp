struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool searchKey(ListNode* head, int key) {
        if (head == nullptr) return false;   // base case: end → nahi mila
        if (head->val == key) return true;   // is node pe mila
        return searchKey(head->next, key);   // baaki list me dhoondo
    }
};
