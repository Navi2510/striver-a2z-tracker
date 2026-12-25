struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* detectCycle(ListNode* head) {
        unordered_set<ListNode*> seen;
        ListNode* temp = head;
        while (temp != nullptr) {
            if (seen.count(temp)) return temp;   // Step 1: pehla node jo dobara dikhe = start
            seen.insert(temp);                   // mark
            temp = temp->next;
        }

        return nullptr;
    }
};
