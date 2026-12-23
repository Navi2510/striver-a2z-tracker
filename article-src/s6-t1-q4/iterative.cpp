struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int getLength(ListNode* head) {
        int cnt = 0;

        ListNode* temp = head;   // Step 1: head ki copy se chalo

        while (temp != nullptr) {   // Step 2: null tak
            cnt++;                  // node gina
            temp = temp->next;      // aage
        }

        return cnt;
    }
};
