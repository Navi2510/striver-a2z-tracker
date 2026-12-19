struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* sort012(ListNode* head) {
        ListNode zeroD(-1), oneD(-1), twoD(-1);
        ListNode* z = &zeroD;
        ListNode* o = &oneD;
        ListNode* w = &twoD;                      // tails of the three lists
        for (ListNode* t = head; t; t = t->next) {
            if (t->val == 0) { z->next = t; z = t; }
            else if (t->val == 1) { o->next = t; o = t; }
            else { w->next = t; w = t; }
        }
        z->next = oneD.next ? oneD.next : twoD.next;   // 0s -> 1s (or 2s if no 1s)
        o->next = twoD.next;                      // 1s -> 2s
        w->next = nullptr;                        // end of the list
        return zeroD.next ? zeroD.next : (oneD.next ? oneD.next : twoD.next);
    }
};
