class LinkedStack {
    struct Node {
        int data;
        Node* next;
        Node(int d, Node* n) : data(d), next(n) {}
    };
    Node* head = nullptr;   // head = stack ka top
    int sz = 0;

public:
    void push(int x) {   // push: naya node aage, wahi top
        head = new Node(x, head);
        sz++;
    }

    int pop() {
        if (!head) return -1;   // pop: khaali → -1
        Node* t = head;
        int x = t->data;
        head = head->next;   // purana top hatao
        delete t;
        sz--;
        return x;
    }

    int top() {
        return head ? head->data : -1;
    }
    bool isEmpty() {
        return head == nullptr;
    }
    int size() {
        return sz;
    }
};
