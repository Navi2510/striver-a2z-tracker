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
    ListNode* kthNode(ListNode* t, int k) {       // k-th node starting from t (1-based)
        k--;
        while (t && k > 0) { t = t->next; k--; }
        return t;
    }
public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode* temp = head;
        ListNode* prevLast = nullptr;
        while (temp != nullptr) {
            ListNode* kth = kthNode(temp, k);
            if (kth == nullptr) {                 // fewer than k nodes left: keep as is
                if (prevLast) prevLast->next = temp;
                break;
            }
            ListNode* nextGroup = kth->next;
            kth->next = nullptr;                  // cut this group off
            reverse(temp);                        // temp is now the group's tail, kth its head
            if (temp == head) head = kth;         // first group gives the new head
            else prevLast->next = kth;            // link previous group to this one
            prevLast = temp;
            temp = nextGroup;
        }
        return head;
    }
};
