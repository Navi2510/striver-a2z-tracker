struct ListNode {
    int val;
    ListNode* next;
    ListNode(int v) : val(v), next(nullptr) {}
};

class Solution {
public:
    ListNode* reverse(ListNode* head) {
        ListNode* prev = nullptr;
        while (head != nullptr) {   // reverse helper
            ListNode* f = head->next;
            head->next = prev;
            prev = head;
            head = f;
        }

        return prev;
    }

    ListNode* kthNode(ListNode* temp, int k) {
        k--;
        while (temp != nullptr && k > 0) {   // temp se k-th node
            temp = temp->next;
            k--;
        }

        return temp;
    }

public:
    ListNode* reverseKGroup(ListNode* head, int k) {
        ListNode* temp = head;   // Step 1: temp = group start, prevLast = pichhle group ka tail
        ListNode* prevLast = nullptr;
        while (temp != nullptr) {
            ListNode* kth = kthNode(temp, k);   // Step 2: group ka k-th node
            if (kth == nullptr) {               // k se kam bache → waisa hi jodo, stop
                if (prevLast) prevLast->next = temp;
                break;
            }

            ListNode* nextGroup = kth->next;   // agla group yaad
            kth->next = nullptr;               // group alag

            reverse(temp);   // Step 3: reverse → temp tail, kth head
            if (temp == head)
                head = kth;   // pehla group → naya head
            else
                prevLast->next = kth;   // pichhla group is group se jode

            prevLast = temp;   // Step 4: aage badho
            temp = nextGroup;
        }

        return head;
    }
};
