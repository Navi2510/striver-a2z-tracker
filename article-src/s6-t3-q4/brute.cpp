struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    bool hasCycle(ListNode* head) {
        unordered_set<ListNode*> seen;   // node references store (values nahi)
        ListNode* temp = head;
        while (temp != nullptr) {
            if (seen.count(temp)) return true;   // Step 1: ye node pehle dekha → loop

            seen.insert(temp);   // Step 2: mark karo
            temp = temp->next;
        }

        return false;   // null aaya → loop nahi
    }
};
