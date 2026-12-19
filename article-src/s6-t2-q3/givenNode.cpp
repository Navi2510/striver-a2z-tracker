struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    // delete the given node (it is never the head)
    void deleteNode(Node* node) {
        Node* back = node->prev;
        Node* front = node->next;
        back->next = front;
        if (front != nullptr) front->prev = back; // it may be the tail
        delete node;
    }
};
