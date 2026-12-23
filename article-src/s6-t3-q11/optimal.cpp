struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* merge(ListNode* a, ListNode* b) {
        ListNode dummy(-1);   // merge: dummy se answer banao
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

    ListNode* findMiddle(ListNode* head) {
        ListNode* slow = head;   // pehla middle (fast ek aage)
        ListNode* fast = head->next;
        while (fast && fast->next) {
            slow = slow->next;
            fast = fast->next->next;
        }

        return slow;
    }

public:
    ListNode* sortList(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return head;   // Step 1: base case: 0/1 node

        ListNode* mid = findMiddle(head);   // Step 2: middle dhoondo
        ListNode* right = mid->next;
        mid->next = nullptr;   // do lists me todo

        ListNode* left = sortList(head);   // Step 3: dono half sort
        right = sortList(right);

        return merge(left, right);   // Step 4: merge
    }
};
