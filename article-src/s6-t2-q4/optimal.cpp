struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* reverseDLL(Node* head) {
        if (head == nullptr || head->next == nullptr) return head;   // 0/1 node → same
        Node* cur = head;
        Node* last = nullptr;

        while (cur != nullptr) {   // Step 1: har node pe
            last = cur->prev;      // prev aur next swap
            cur->prev = cur->next;
            cur->next = last;

            cur = cur->prev;   // Step 2: purana next ab prev me → aage
        }

        return last->prev;   // Step 3: naya head = purana tail
    }
};
