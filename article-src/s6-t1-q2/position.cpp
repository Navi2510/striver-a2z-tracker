struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // insert val so that it becomes the k-th node (1-based); k = length + 1 means at the end
    ListNode* insertAtK(ListNode* head, int val, int k) {
        if (k == 1) {                             // new head
            ListNode* node = new ListNode(val);
            node->next = head;
            return node;
        }
        int cnt = 0;
        ListNode* temp = head;
        while (temp != nullptr) {
            cnt++;
            if (cnt == k - 1) {                   // temp is the node just before position k
                ListNode* node = new ListNode(val);
                node->next = temp->next;
                temp->next = node;
                break;
            }
            temp = temp->next;
        }
        return head;                              // k too large: list unchanged
    }
};
