struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* deleteK(ListNode* head, int k) {
        if (head == nullptr) return nullptr;
        if (k == 1) {   // k = 1 → head delete
            ListNode* t = head->next;
            delete head;
            return t;
        }

        int cnt = 0;
        ListNode* temp = head;
        ListNode* prev = nullptr;

        while (temp != nullptr) {   // Step 1: prev aur temp saath chalo
            cnt++;
            if (cnt == k) {   // temp = k-th node

                prev->next = temp->next;   // Step 2: prev temp ko skip kare
                delete temp;
                break;
            }

            prev = temp;   // dono aage
            temp = temp->next;
        }

        return head;
    }
};
