struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

class Solution {
public:
    Node* reverseDLL(Node* head) {
        stack<int> st;
        for (Node* t = head; t != nullptr; t = t->next) st.push(t->data);   // 1st pass: push values
        for (Node* t = head; t != nullptr; t = t->next) { t->data = st.top(); st.pop(); }   // 2nd pass
        return head;
    }
};
