#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node* prev;
    Node(int d) : data(d), next(nullptr), prev(nullptr) {}
};

// array -> doubly linked list
Node* convertArr2DLL(vector<int>& arr) {
    Node* head = new Node(arr[0]);
    Node* back = head;                       // last node built so far
    for (int i = 1; i < (int)arr.size(); i++) {
        Node* temp = new Node(arr[i]);
        temp->prev = back;                   // new node points back
        back->next = temp;                   // old last points forward
        back = temp;
    }
    return head;
}

int main() {
    vector<int> arr = {1, 3, 5, 7};
    Node* head = convertArr2DLL(arr);
    Node* tail = head;
    string f, b;
    for (Node* t = head; t; t = t->next) { f += to_string(t->data) + " "; tail = t; }
    for (Node* t = tail; t; t = t->prev) b += to_string(t->data) + " ";
    f.pop_back(); b.pop_back();
    cout << "forward:  " << f << "\n";
    cout << "backward: " << b << "\n";
}
