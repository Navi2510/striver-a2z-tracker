struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    // do sorted lists merge (merge sort wala merge)
    ListNode* merge(ListNode* a, ListNode* b) {
        ListNode dummy(-1);
        ListNode* t = &dummy;
        while (a && b) {
            if (a->val <= b->val) {   // chhota node jodo
                t->next = a;
                a = a->next;
            } else {
                t->next = b;
                b = b->next;
            }
            t = t->next;
        }
        t->next = a ? a : b;   // bacha hua seedha jodo
        return dummy.next;
    }

    ListNode* mergeKLists(vector<ListNode*>& lists) {
        ListNode* res = nullptr;

        for (ListNode* h : lists) res = merge(res, h);   // Step 1: ek-ek list result me merge
        return res;
    }
};
