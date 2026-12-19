struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // delete the k-th node (1-based); unchanged if k > length
    ListNode* deleteK(ListNode* head, int k) {
        if (head == nullptr) return nullptr;
        if (k == 1) { ListNode* t = head->next; delete head; return t; }
        int cnt = 0;
        ListNode* temp = head;
        ListNode* prev = nullptr;
        while (temp != nullptr) {
            cnt++;
            if (cnt == k) {
                prev->next = temp->next;          // skip over temp
                delete temp;
                break;
            }
            prev = temp;
            temp = temp->next;
        }
        return head;
    }
};
