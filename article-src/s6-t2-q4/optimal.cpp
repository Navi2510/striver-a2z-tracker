struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* reverseDLL(Node* head) {
        if (head == nullptr || head->next == nullptr) return head;
        Node* cur = head;
        Node* last = nullptr;
        while (cur != nullptr) {
            last = cur->prev;                     // swap prev and next of cur
            cur->prev = cur->next;
            cur->next = last;
            cur = cur->prev;                      // old next is now in prev
        }
        return last->prev;                        // new head (the old tail)
    }
};
