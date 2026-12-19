struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* merge(ListNode* a, ListNode* b) {
        ListNode dummy(-1);
        ListNode* t = &dummy;
        while (a && b) {
            if (a->val <= b->val) { t->next = a; a = a->next; }
            else { t->next = b; b = b->next; }
            t = t->next;
        }
        t->next = a ? a : b;                      // attach what is left
        return dummy.next;
    }
    // middle for splitting: the first middle in even-length lists
    ListNode* findMiddle(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head->next;
        while (fast && fast->next) { slow = slow->next; fast = fast->next->next; }
        return slow;
    }
public:
    ListNode* sortList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;
        ListNode* mid = findMiddle(head);
        ListNode* right = mid->next;
        mid->next = nullptr;                      // split into two lists
        ListNode* left = sortList(head);
        right = sortList(right);
        return merge(left, right);
    }
};
