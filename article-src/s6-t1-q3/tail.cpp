struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteTail(ListNode* head) {
        if (head == nullptr || head->next == nullptr) {       // 0 or 1 node
            delete head;
            return nullptr;
        }
        ListNode* temp = head;
        while (temp->next->next != nullptr) temp = temp->next;   // stop at the second-last node
        delete temp->next;
        temp->next = nullptr;                     // cut off the last node
        return head;
    }
};
