struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* insertAtK(ListNode* head, int val, int k) {
        if (k == 1) {   // k = 1 → naya head
            ListNode* node = new ListNode(val);
            node->next = head;
            return node;
        }

        int cnt = 0;
        ListNode* temp = head;

        while (temp != nullptr) {   // Step 1: k-1 th node dhoondo
            cnt++;
            if (cnt == k - 1) {   // temp = position k se pehle wala
                ListNode* node = new ListNode(val);

                node->next = temp->next;   // Step 2: pehle naya node aage wale ko pakde
                temp->next = node;         // phir temp naye ko point kare
                break;
            }

            temp = temp->next;
        }

        return head;   // k bada → list same
    }
};
