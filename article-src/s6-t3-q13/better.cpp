struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* getIntersectionNode(ListNode* a, ListNode* b) {
        int n1 = 0, n2 = 0;

        ListNode* temp = a;   // Step 1: dono lengths
        while (temp != nullptr) {
            n1++;
            temp = temp->next;
        }
        temp = b;
        while (temp != nullptr) {
            n2++;
            temp = temp->next;
        }

        while (n1 > n2) {   // Step 2: lambi list ke extra nodes skip
            a = a->next;
            n1--;
        }
        while (n2 > n1) {
            b = b->next;
            n2--;
        }

        while (a != b) {   // Step 3: saath chalo jab tak same node na mile
            a = a->next;
            b = b->next;
        }

        return a;
    }
};
