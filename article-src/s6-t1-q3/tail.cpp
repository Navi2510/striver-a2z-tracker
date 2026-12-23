struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteTail(ListNode* head) {
        if (head == nullptr || head->next == nullptr) {
            delete head;
            return nullptr;   // 0 ya 1 node → khaali
        }

        ListNode* temp = head;

        while (temp->next->next != nullptr) temp = temp->next;   // Step 1: second-last node tak
        delete temp->next;

        temp->next = nullptr;   // Step 2: last ko kaat do
        return head;
    }
};
