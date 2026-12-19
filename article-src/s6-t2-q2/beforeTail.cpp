struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* insertBeforeTail(Node* head, int val) {
        if (head == nullptr) return new Node(val);
        if (head->next == nullptr) {              // single node: insert before head
            Node* node = new Node(val);
            node->next = head;
            head->prev = node;
            return node;
        }
        Node* tail = head;
        while (tail->next != nullptr) tail = tail->next;
        Node* back = tail->prev;                  // node before the tail
        Node* node = new Node(val);
        node->prev = back; node->next = tail;     // 1. new node's links
        back->next = node; tail->prev = node;     // 2. neighbours point to it
        return head;
    }
};
