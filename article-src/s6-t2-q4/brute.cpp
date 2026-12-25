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
        Node* temp = head;
        while (temp != nullptr) {
            st.push(temp->data);
            temp = temp->next;
        }

        temp = head;   // Step 2: dusre pass me ulti values likho
        while (temp != nullptr) {
            temp->data = st.top();
            st.pop();
            temp = temp->next;
        }

        return head;
    }
};
