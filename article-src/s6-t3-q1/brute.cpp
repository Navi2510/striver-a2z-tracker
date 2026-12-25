struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* middleNode(ListNode* head) {
        int n = 0;

        ListNode* temp = head;   // Step 1: length gino
        while (temp != nullptr) {
            n++;
            temp = temp->next;
        }
        temp = head;

        int cnt = 0;   // Step 2: n/2 steps chalo
        while (cnt < n / 2) {
            temp = temp->next;
            cnt++;
        }
        return temp;
    }
};
