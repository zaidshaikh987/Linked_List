/**
 * Problem: Print Linked List
 * Pattern: Traversal
 * 
 * Approach:
 * Iterate through the linked list using a 'curr' pointer. Print 'curr->val' and move 'curr' to 'curr->next' until 'curr' is null.
 * 
 * Time Complexity: O(N)
 * Space Complexity: O(1)
 */

#include <iostream>
using namespace std;

// Definition for singly-linked list.
struct ListNode {
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {}
    ListNode(int x) : val(x), next(nullptr) {}
    ListNode(int x, ListNode *next) : val(x), next(next) {}
};

class Solution {
public:
    void printList(ListNode* head) {
        ListNode* curr = head;
        while (curr != nullptr) {
            cout << curr->val << " ";
            curr = curr->next;
        }
        cout << endl;
    }
};
