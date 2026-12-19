struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // insert val just before the first node whose value is x
    ListNode* insertBeforeValue(ListNode* head, int val, int x) {
        if (head == nullptr) return nullptr;
        if (head->val == x) {                     // x is at the head: new head
            ListNode* node = new ListNode(val);
            node->next = head;
            return node;
        }
        ListNode* temp = head;
        while (temp->next != nullptr) {
            if (temp->next->val == x) {           // look one node ahead
                ListNode* node = new ListNode(val);
                node->next = temp->next;
                temp->next = node;
                break;
            }
            temp = temp->next;
        }
        return head;                              // x not found: unchanged
    }
};
