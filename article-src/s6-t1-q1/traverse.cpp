#include <bits/stdc++.h>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int d) : data(d), next(nullptr) {}
};

int main() {
    Node* head = new Node(2);
    head->next = new Node(5);
    head->next->next = new Node(8);
    head->next->next->next = new Node(7);
    Node* temp = head;                         // never move head itself
    string out;
    while (temp != nullptr) {
        out += to_string(temp->data) + " ";
        temp = temp->next;
    }
    out.pop_back();
    cout << out << "\n";
    return 0;
}
