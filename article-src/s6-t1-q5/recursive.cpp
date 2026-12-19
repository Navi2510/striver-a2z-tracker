struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool searchKey(ListNode* head, int key) {
        if (head == nullptr) return false;        // reached the end: not found
        if (head->val == key) return true;
        return searchKey(head->next, key);        // search the rest
    }
};
