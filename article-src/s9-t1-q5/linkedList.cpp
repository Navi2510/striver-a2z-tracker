class LinkedStack {
    struct Node {
        int data; Node* next;
        Node(int d, Node* n) : data(d), next(n) {}
    };
    Node* head = nullptr;                          // head = top of the stack
    int sz = 0;
public:
    void push(int x) { head = new Node(x, head); sz++; }   // new node in front
    int pop() {
        if (!head) return -1;
        Node* t = head;
        int x = t->data;
        head = head->next;                         // drop the old top
        delete t;
        sz--;
        return x;
    }
    int top() { return head ? head->data : -1; }
    bool isEmpty() { return head == nullptr; }
    int size() { return sz; }
};
