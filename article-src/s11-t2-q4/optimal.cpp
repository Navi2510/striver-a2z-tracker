struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* mergeKLists(vector<ListNode*>& lists) {
        auto cmp = [](ListNode* a, ListNode* b) {
            return a->val > b->val;
        };
        priority_queue<ListNode*, vector<ListNode*>, decltype(cmp)> pq(cmp);   // min-heap: har list ka current head
        for (ListNode* h : lists)

            if (h) pq.push(h);   // Step 1: saare heads heap me
        ListNode dummy(-1);
        ListNode* t = &dummy;
        while (!pq.empty()) {
            ListNode* node = pq.top();   // Step 2: sabse chhota head nikaalo
            pq.pop();
            t->next = node;   // answer me jodo
            t = t->next;

            if (node->next) pq.push(node->next);   // Step 3: usi list ka agla node heap me
        }
        return dummy.next;
    }
};
