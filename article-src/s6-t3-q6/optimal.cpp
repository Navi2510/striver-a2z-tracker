struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int lengthOfLoop(ListNode* head) {
        ListNode* slow = head;
        ListNode* fast = head;
        while (fast != nullptr && fast->next != nullptr) {
            slow = slow->next;   // Step 1: slow 1, fast 2 step
            fast = fast->next->next;
            if (slow == fast) {   // loop ke andar mile

                int cnt = 1;   // Step 2: wahan se ek chakkar
                ListNode* temp = slow->next;
                while (temp != slow) {   // wapas aane tak gino
                    cnt++;
                    temp = temp->next;
                }

                return cnt;
            }
        }

        return 0;
    }
};
