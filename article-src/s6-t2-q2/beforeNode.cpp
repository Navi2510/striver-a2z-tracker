struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    // insert val before the given node (which is never the head)
    void insertBeforeNode(Node* node, int val) {
        Node* back = node->prev;
        Node* nn = new Node(val);
        nn->prev = back; nn->next = node;
        back->next = nn; node->prev = nn;
    }
};
