struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    void deleteNode(Node* node) {
        Node* back = node->prev;   // Step 1: peeche aur aage wale
        Node* front = node->next;

        back->next = front;                         // Step 2: peeche wala aage ko
        if (front != nullptr) front->prev = back;   // aage wala (ho to) peeche ko
        delete node;                                // node alag/free
    }
};
