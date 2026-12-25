struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* rotateRight(ListNode* head, int k) {
        if (head == nullptr || head->next == nullptr) return head;   // 0/1 node
        int n = 0;

        ListNode* temp = head;   // Step 1: length
        while (temp != nullptr) {
            n++;
            temp = temp->next;
        }
        k %= n;   // n rotations = kuch nahi

        for (int r = 0; r < k; r++) {   // Step 2: k baar ek-ek rotate
            temp = head;
            while (temp->next->next != nullptr) temp = temp->next;   // second-last node
            ListNode* last = temp->next;
            temp->next = nullptr;
            last->next = head;   // last node front pe
            head = last;
        }

        return head;
    }
};
