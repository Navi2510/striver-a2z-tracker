struct Node {
    int data;
    Node* next;
    Node* child;
    Node(int d) : data(d), next(nullptr), child(nullptr) {}
};

class Solution {
public:
    Node* flatten(Node* root) {
        vector<int> vals;
        for (Node* h = root; h; h = h->next)
            for (Node* c = h; c; c = c->child) vals.push_back(c->data);  // collect every value
        sort(vals.begin(), vals.end());
        Node dummy(-1);
        Node* t = &dummy;
        for (int v : vals) { t->child = new Node(v); t = t->child; }     // one vertical list
        return dummy.child;
    }
};
