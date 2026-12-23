struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    void insertBeforeNode(Node* node, int val) {
        Node* back = node->prev;   // Step 1: diye node ka pehla
        Node* nn = new Node(val);

        nn->prev = back;   // Step 2: naye ke links
        nn->next = node;

        back->next = nn;   // Step 3: neighbours update
        node->prev = nn;
    }
};
