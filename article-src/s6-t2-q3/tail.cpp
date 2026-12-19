struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* deleteTail(Node* head) {
        if (head == nullptr || head->next == nullptr) { delete head; return nullptr; }
        Node* tail = head;
        while (tail->next != nullptr) tail = tail->next;
        Node* back = tail->prev;
        back->next = nullptr;                     // second-last becomes the last
        delete tail;
        return head;
    }
};
