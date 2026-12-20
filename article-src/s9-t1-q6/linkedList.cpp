class LinkedQueue {
    struct Node {
        int data; Node* next;
        Node(int d) : data(d), next(nullptr) {}
    };
    Node* head = nullptr;                          // remove at head (front)
    Node* tail = nullptr;                          // add at tail (rear)
    int sz = 0;
public:
    void push(int x) {
        Node* n = new Node(x);
        if (!tail) head = tail = n;                // first element
        else { tail->next = n; tail = n; }
        sz++;
    }
    int pop() {
        if (!head) return -1;
        Node* t = head;
        int x = t->data;
        head = head->next;
        if (!head) tail = nullptr;                 // queue became empty
        delete t;
        sz--;
        return x;
    }
    int front() { return head ? head->data : -1; }
    bool isEmpty() { return head == nullptr; }
    int size() { return sz; }
};
