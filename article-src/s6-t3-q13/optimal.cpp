struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* getIntersectionNode(ListNode* headA, ListNode* headB) {
        if (headA == nullptr || headB == nullptr) return nullptr;   // koi list khaali
        ListNode* a = headA;
        ListNode* b = headB;

        while (a != b) {                            // Step 1: jab tak same node nahi
            a = (a == nullptr) ? headB : a->next;   // end pe dusri list pe jump
            b = (b == nullptr) ? headA : b->next;
        }

        return a;   // Step 2: dono lenA+lenB chale → same jagah (ya null)
    }
};
