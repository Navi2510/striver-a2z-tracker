struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* oddEvenList(ListNode* head) {
        vector<int> vals;
        if (head == nullptr || head->next == nullptr) return head;

        // Step 1: odd positions ki values (1st, 3rd, 5th …) — do-do kadam
        ListNode* temp = head;
        while (temp != nullptr && temp->next != nullptr) {
            vals.push_back(temp->val);
            temp = temp->next->next;
        }
        if (temp != nullptr) vals.push_back(temp->val);   // odd length → aakhri node bacha

        // even positions ki values (2nd, 4th …)
        temp = head->next;
        while (temp != nullptr && temp->next != nullptr) {
            vals.push_back(temp->val);
            temp = temp->next->next;
        }
        if (temp != nullptr) vals.push_back(temp->val);

        // Step 2: usi order me overwrite
        temp = head;
        int i = 0;
        while (temp != nullptr) {
            temp->val = vals[i];
            i++;
            temp = temp->next;
        }

        return head;
    }
};
