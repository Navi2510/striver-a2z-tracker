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

public:
    bool isPalindrome(ListNode* head) {
        if (head == nullptr || head->next == nullptr) return true;   // 0/1 node → palindrome
        ListNode* slow = head;
        ListNode* fast = head;

        while (fast->next != nullptr && fast->next->next != nullptr) {   // Step 1: slow pehle half ke end pe
            slow = slow->next;
            fast = fast->next->next;
        }

        ListNode* second = reverse(slow->next);   // Step 2: second half reverse
        ListNode* a = head;
        ListNode* b = second;
        bool ok = true;
        while (b != nullptr) {
            if (a->val != b->val) {   // Step 3: dono halves compare
                ok = false;
                break;
            }

            a = a->next;
            b = b->next;
        }

        slow->next = reverse(second);   // Step 4: list wapas theek
        return ok;
    }
};
