struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // delete the first node whose value is x
    ListNode* deleteValue(ListNode* head, int x) {
        if (head == nullptr) return nullptr;
        if (head->val == x) { ListNode* t = head->next; delete head; return t; }
        ListNode* temp = head;
        ListNode* prev = nullptr;
        while (temp != nullptr) {
            if (temp->val == x) {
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
