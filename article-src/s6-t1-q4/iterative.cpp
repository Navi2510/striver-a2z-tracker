struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    int getLength(ListNode* head) {
        int cnt = 0;
        ListNode* temp = head;
        while (temp != nullptr) {                 // visit every node once
            cnt++;
            temp = temp->next;
        }
        return cnt;
    }
};
