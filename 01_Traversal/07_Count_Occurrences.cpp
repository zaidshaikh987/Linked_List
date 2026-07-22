/**
 * Problem: Count Occurrences
 * Pattern: Traversal
 * 
 * Approach:
 * Traverse the linked list and maintain a counter. If the current node's value equals the target, increment the counter.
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
    int countOccurrences(ListNode* head, int target) {
        int count = 0;
        ListNode* curr = head;
        while (curr != nullptr) {
            if (curr->val == target) {
                count++;
            }
            curr = curr->next;
        }
        return count;
    }
};
