struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverse(ListNode* head) {
        ListNode* prev = nullptr;
        while (head) { ListNode* f = head->next; head->next = prev; prev = head; head = f; }
        return prev;
    }
public:
    bool isPalindrome(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return true;
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast->next != nullptr && fast->next->next != nullptr) {   // slow: end of the 1st half
            slow = slow->next;
            fast = fast->next->next;
        }
        ListNode* second = reverse(slow->next);   // reverse the second half
        ListNode* a = head;
        ListNode* b = second;
        bool ok = true;
        while (b != nullptr) {
            if (a->val != b->val) { ok = false; break; }
            a = a->next; b = b->next;
        }
        slow->next = reverse(second);             // restore the list
        return ok;
    }
};
