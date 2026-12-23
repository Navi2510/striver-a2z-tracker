class LinkedQueue {
    struct Node {
        int data;
        Node* next;
        Node(int d) : data(d), next(nullptr) {}
    };
    Node* head = nullptr;   // front se hatao, rear pe jodo
    Node* tail = nullptr;
    int sz = 0;

public:
    void push(int x) {
        Node* n = new Node(x);
        if (!tail)
            head = tail = n;   // push: pehla element
        else {                 // rear ke baad jodo
            tail->next = n;
            tail = n;
        }

        sz++;
    }

    int pop() {
        if (!head) return -1;
        Node* t = head;
        int x = t->data;
        head = head->next;           // pop: front aage
        if (!head) tail = nullptr;   // khaali ho gaya → rear bhi null
        delete t;
        sz--;
        return x;
    }

    int front() {
        return head ? head->data : -1;
    }
    bool isEmpty() {
        return head == nullptr;
    }
    int size() {
        return sz;
    }
};
