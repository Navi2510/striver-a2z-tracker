struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* deleteTail(Node* head) {
        if (head == nullptr || head->next == nullptr) {
            delete head;
            return nullptr;
        }

        Node* tail = head;

        while (tail->next != nullptr) tail = tail->next;   // Step 1: tail tak
        Node* back = tail->prev;

        back->next = nullptr;   // Step 2: second-last ab last
        delete tail;            // tail alag/free
        return head;
    }
};
