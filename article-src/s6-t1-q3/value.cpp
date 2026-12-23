struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteValue(ListNode* head, int x) {
        if (head == nullptr) return nullptr;
        if (head->val == x) {   // x head pe
            ListNode* t = head->next;
            delete head;
            return t;
        }

        ListNode* temp = head;
        ListNode* prev = nullptr;

        while (temp != nullptr) {   // Step 1: x dhoondo
            if (temp->val == x) {
                prev->next = temp->next;   // Step 2: skip karke delete
                delete temp;
                break;
            }

            prev = temp;   // dono aage
            temp = temp->next;
        }

        return head;
    }
};
