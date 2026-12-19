struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* deleteHead(Node* head) {
        if (head == nullptr || head->next == nullptr) { delete head; return nullptr; }
        Node* newHead = head->next;
        newHead->prev = nullptr;                  // new head has nothing before it
        delete head;
        return newHead;
    }
};
