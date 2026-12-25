#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int d) : data(d), next(nullptr) {}
};

Node* arrayToList(vector<int>& arr) {
    Node* head = new Node(arr[0]);
    Node* mover = head;   // last node built so far
    for (size_t i = 1; i < arr.size(); i++) {
        mover->next = new Node(arr[i]);   // link a new node
        mover = mover->next;              // move to it
    }

    return head;
}

int main() {
    vector<int> arr = {2, 5, 8, 7};
    Node* head = arrayToList(arr);
    Node* temp = head;
    while (temp != nullptr) {
        cout << temp->data << " -> ";
        temp = temp->next;
    }
    cout << "null\n";
    return 0;
}
