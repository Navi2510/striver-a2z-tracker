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

        // Step 1: pehle pass me values stack me
        for (Node* t = head; t != nullptr; t = t->next) st.push(t->data);

        for (Node* t = head; t != nullptr; t = t->next) {   // Step 2: dusre pass me ulti values likho
            t->data = st.top();
            st.pop();
        }

        return head;
    }
};
