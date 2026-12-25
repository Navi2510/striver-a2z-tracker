struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* getIntersectionNode(ListNode* a, ListNode* b) {
        unordered_set<ListNode*> seen;

        ListNode* temp = a;   // Step 1: A ke saare nodes set me
        while (temp != nullptr) {
            seen.insert(temp);
            temp = temp->next;
        }
        temp = b;
        while (temp != nullptr) {
            if (seen.count(temp)) return temp;   // Step 2: B ka pehla node jo set me ho
            temp = temp->next;
        }
        return nullptr;
    }
};
