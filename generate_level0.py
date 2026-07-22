import os

def create_file(directory, filename, content):
    filepath = os.path.join(directory, filename)
    with open(filepath, 'w') as f:
        f.write(content)

boilerplate = """/**
 * Problem: {problem_name}
 * Pattern: {pattern_name}
 * 
 * Approach:
 * {approach}
 * 
 * Time Complexity: {tc}
 * Space Complexity: {sc}
 */

#include <iostream>
using namespace std;

// Definition for singly-linked list.
struct ListNode {{
    int val;
    ListNode *next;
    ListNode() : val(0), next(nullptr) {{}}
    ListNode(int x) : val(x), next(nullptr) {{}}
    ListNode(int x, ListNode *next) : val(x), next(next) {{}}
}};

class Solution {{
public:
{solution}
}};
"""

level0_dir = "C:\\Users\\MD.ZAID SHAIKH\\Documents\\Linked_List\\01_Traversal"

# Problem 1: Print Linked List
prob1 = boilerplate.format(
    problem_name="Print Linked List",
    pattern_name="Traversal",
    approach="Iterate through the linked list using a 'curr' pointer. Print 'curr->val' and move 'curr' to 'curr->next' until 'curr' is null.",
    tc="O(N)",
    sc="O(1)",
    solution="    void printList(ListNode* head) {\n        ListNode* curr = head;\n        while (curr != nullptr) {\n            cout << curr->val << \" \";\n            curr = curr->next;\n        }\n        cout << endl;\n    }"
)
create_file(level0_dir, "01_Print_Linked_List.cpp", prob1)

# Problem 2: Count Nodes
prob2 = boilerplate.format(
    problem_name="Count Nodes",
    pattern_name="Traversal",
    approach="Iterate through the list and maintain a counter. Increment the counter for every node visited.",
    tc="O(N)",
    sc="O(1)",
    solution="    int countNodes(ListNode* head) {\n        int count = 0;\n        ListNode* curr = head;\n        while (curr != nullptr) {\n            count++;\n            curr = curr->next;\n        }\n        return count;\n    }"
)
create_file(level0_dir, "02_Count_Nodes.cpp", prob2)

# Problem 3: Sum of Nodes
prob3 = boilerplate.format(
    problem_name="Sum of Nodes",
    pattern_name="Traversal",
    approach="Traverse the linked list while maintaining a running sum of all node values.",
    tc="O(N)",
    sc="O(1)",
    solution="    int sumOfNodes(ListNode* head) {\n        int sum = 0;\n        ListNode* curr = head;\n        while (curr != nullptr) {\n            sum += curr->val;\n            curr = curr->next;\n        }\n        return sum;\n    }"
)
create_file(level0_dir, "03_Sum_of_Nodes.cpp", prob3)

# Problem 4: Find Maximum Node
prob4 = boilerplate.format(
    problem_name="Find Maximum Node",
    pattern_name="Traversal",
    approach="Maintain a 'max_val' variable initialized to a very small number (or the first node's value). Traverse the list and update 'max_val' if a larger value is found.",
    tc="O(N)",
    sc="O(1)",
    solution="    int findMaxNode(ListNode* head) {\n        if (!head) return -1; // Assuming list contains positive integers or we handle empty list differently\n        int max_val = head->val;\n        ListNode* curr = head->next;\n        while (curr != nullptr) {\n            if (curr->val > max_val) {\n                max_val = curr->val;\n            }\n            curr = curr->next;\n        }\n        return max_val;\n    }"
)
create_file(level0_dir, "04_Find_Maximum_Node.cpp", prob4)

# Problem 5: Find Minimum Node
prob5 = boilerplate.format(
    problem_name="Find Minimum Node",
    pattern_name="Traversal",
    approach="Similar to finding the maximum, maintain a 'min_val' and update it during traversal if a smaller value is encountered.",
    tc="O(N)",
    sc="O(1)",
    solution="    int findMinNode(ListNode* head) {\n        if (!head) return -1;\n        int min_val = head->val;\n        ListNode* curr = head->next;\n        while (curr != nullptr) {\n            if (curr->val < min_val) {\n                min_val = curr->val;\n            }\n            curr = curr->next;\n        }\n        return min_val;\n    }"
)
create_file(level0_dir, "05_Find_Minimum_Node.cpp", prob5)

# Problem 6: Search Element
prob6 = boilerplate.format(
    problem_name="Search Element",
    pattern_name="Traversal",
    approach="Perform a linear search by traversing the list and checking if 'curr->val == target'. Return true if found, false otherwise.",
    tc="O(N)",
    sc="O(1)",
    solution="    bool searchElement(ListNode* head, int target) {\n        ListNode* curr = head;\n        while (curr != nullptr) {\n            if (curr->val == target) {\n                return true;\n            }\n            curr = curr->next;\n        }\n        return false;\n    }"
)
create_file(level0_dir, "06_Search_Element.cpp", prob6)

# Problem 7: Count Occurrences
prob7 = boilerplate.format(
    problem_name="Count Occurrences",
    pattern_name="Traversal",
    approach="Traverse the linked list and maintain a counter. If the current node's value equals the target, increment the counter.",
    tc="O(N)",
    sc="O(1)",
    solution="    int countOccurrences(ListNode* head, int target) {\n        int count = 0;\n        ListNode* curr = head;\n        while (curr != nullptr) {\n            if (curr->val == target) {\n                count++;\n            }\n            curr = curr->next;\n        }\n        return count;\n    }"
)
create_file(level0_dir, "07_Count_Occurrences.cpp", prob7)

# Problem 8: Print Reverse (without changing list)
prob8 = boilerplate.format(
    problem_name="Print Reverse (without changing list)",
    pattern_name="Traversal / Recursion Intuition",
    approach="Use recursion. First, make the recursive call to `printReverse(curr->next)`, and then print the current node's value after the recursive call returns.",
    tc="O(N)",
    sc="O(N) due to call stack",
    solution="    void printReverse(ListNode* head) {\n        if (head == nullptr) return;\n        printReverse(head->next);\n        cout << head->val << \" \";\n    }"
)
create_file(level0_dir, "08_Print_Reverse.cpp", prob8)

print("Level 0 generated successfully!")
