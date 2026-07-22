/**
 * Problem: Insert at Position K
 * Pattern: Insertion
 * 
 * Approach:
 * If K=1, insert at beginning. Otherwise, traverse to the (K-1)th node, then insert the new node between (K-1)th and Kth node.
 * 
 * Time Complexity: O(K)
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
    ListNode* insertAtPosition(ListNode* head, int val, int k) {
        if (k == 1) {
            ListNode* newNode = new ListNode(val);
            newNode->next = head;
            return newNode;
        }
        ListNode* curr = head;
        for (int i = 1; i < k - 1 && curr != nullptr; ++i) {
            curr = curr->next;
        }
        if (curr != nullptr) {
            ListNode* newNode = new ListNode(val);
            newNode->next = curr->next;
            curr->next = newNode;
        }
        return head;
    }
};
