struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* insertBeforeHead(Node* head, int val) {
        Node* node = new Node(val);

        node->next = head;                        // Step 1: naya node head ko point kare
        if (head != nullptr) head->prev = node;   // purana head peeche naye ko
        return node;                              // naya head
    }
};
