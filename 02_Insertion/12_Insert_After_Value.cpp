/**
 * Problem: Insert After Given Value
 * Pattern: Insertion
 * 
 * Approach:
 * Search for the node with the target value. If found, insert the new node right after it.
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
    ListNode* insertAfterValue(ListNode* head, int target, int val) {
        ListNode* curr = head;
        while (curr != nullptr && curr->val != target) {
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
