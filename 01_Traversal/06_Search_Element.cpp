/**
 * Problem: Search Element
 * Pattern: Traversal
 * 
 * Approach:
 * Perform a linear search by traversing the list and checking if 'curr->val == target'. Return true if found, false otherwise.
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
    bool searchElement(ListNode* head, int target) {
        ListNode* curr = head;
        while (curr != nullptr) {
            if (curr->val == target) {
                return true;
            }
            curr = curr->next;
        }
        return false;
    }
};
