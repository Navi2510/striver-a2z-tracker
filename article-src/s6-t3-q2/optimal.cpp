struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverseList(ListNode* head) {
        ListNode* prev = nullptr;   // Step 1: prev null, temp head
        ListNode* temp = head;

        while (temp != nullptr) {           // Step 2: har node pe
            ListNode* front = temp->next;   // aage ka raasta save
            temp->next = prev;              // arrow ulto
            prev = temp;                    // prev aage
            temp = front;                   // temp aage
        }

        return prev;   // Step 3: purana tail = naya head
    }
};
