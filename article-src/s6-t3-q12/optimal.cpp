struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* sort012(ListNode* head) {
        ListNode zeroD(-1), oneD(-1), twoD(-1);   // teen dummy heads
        ListNode* z = &zeroD;                     // teeno lists ke tails
        ListNode* o = &oneD;
        ListNode* w = &twoD;
        for (ListNode* t = head; t; t = t->next) {
            if (t->val == 0) {   // Step 1: node apni list ke end me
                z->next = t;
                z = t;
            } else if (t->val == 1) {
                o->next = t;
                o = t;
            } else {
                w->next = t;
                w = t;
            }
        }

        z->next = oneD.next ? oneD.next : twoD.next;   // Step 2: 0s → 1s (1s na hon to 2s)
        o->next = twoD.next;                           // 1s → 2s
        w->next = nullptr;                             // list ka end

        // Step 3: pehli non-empty list ka head
        return zeroD.next ? zeroD.next : (oneD.next ? oneD.next : twoD.next);
    }
};
