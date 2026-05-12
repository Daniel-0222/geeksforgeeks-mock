"""
Seed data script for GeeksforGeeks Mock.
Populates the database with sample categories, articles, problems, and comments.
"""

import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database', 'geeksforgeeks.db')
SCHEMA = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database', 'schema.sql')


def seed():
    """Seed the database with sample data."""
    # Initialize fresh database
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    if os.path.exists(DATABASE):
        os.remove(DATABASE)

    db = sqlite3.connect(DATABASE)
    db.execute("PRAGMA foreign_keys = ON")

    # Create schema
    with open(SCHEMA, 'r') as f:
        db.executescript(f.read())

    # ============================================================
    # CATEGORIES
    # ============================================================
    categories = [
        ('Data Structures', 'data-structures', 'Arrays, Linked Lists, Trees, Graphs, and more', 'fas fa-database', 45),
        ('Algorithms', 'algorithms', 'Sorting, Searching, Dynamic Programming, Greedy', 'fas fa-code-branch', 38),
        ('Python', 'python', 'Python programming tutorials and examples', 'fab fa-python', 30),
        ('Java', 'java', 'Java programming tutorials and examples', 'fab fa-java', 25),
        ('Web Development', 'web-development', 'HTML, CSS, JavaScript, React, Node.js', 'fas fa-globe', 20),
        ('Database', 'database', 'SQL, NoSQL, MongoDB, MySQL', 'fas fa-server', 15),
        ('Operating Systems', 'operating-systems', 'Process management, Memory, File systems', 'fas fa-desktop', 12),
        ('Computer Networks', 'computer-networks', 'TCP/IP, HTTP, DNS, Network Security', 'fas fa-network-wired', 10),
    ]

    db.executemany(
        'INSERT INTO categories (name, slug, description, icon, article_count) VALUES (?, ?, ?, ?, ?)',
        categories
    )

    # ============================================================
    # ARTICLES
    # ============================================================
    articles = [
        # Data Structures articles
        (
            'Array Data Structure - Complete Guide',
            'array-data-structure-complete-guide',
            1, 'Easy',
            '''<p>An <strong>array</strong> is a collection of items of the same data type stored at contiguous memory locations. This makes it easier to calculate the position of each element by simply adding an offset to a base value.</p>

<h2>Why Arrays?</h2>
<p>Arrays store multiple items of the same type together. This allows for efficient access to elements using indices.</p>

<h2>Properties of Arrays</h2>
<ul>
<li>Elements are stored in contiguous memory locations</li>
<li>Each element can be accessed directly using its index</li>
<li>Arrays have a fixed size (in most languages)</li>
<li>All elements must be of the same data type</li>
</ul>

<h2>Operations on Arrays</h2>
<h3>1. Traversal</h3>
<p>Visiting each element of the array exactly once.</p>

<h3>2. Insertion</h3>
<p>Adding a new element at a given position.</p>

<h3>3. Deletion</h3>
<p>Removing an element from a given position.</p>

<h3>4. Searching</h3>
<p>Finding an element in the array (Linear Search or Binary Search).</p>

<h2>Advantages</h2>
<ul>
<li>Random access of elements using index - O(1)</li>
<li>Cache friendly due to contiguous memory</li>
<li>Easy to iterate</li>
</ul>

<h2>Disadvantages</h2>
<ul>
<li>Fixed size - cannot grow dynamically</li>
<li>Insertion and deletion are costly - O(n)</li>
<li>Wastes memory if not fully utilized</li>
</ul>''',
            '''# Python implementation of basic array operations

# Creating an array
arr = [10, 20, 30, 40, 50]

# Traversal
def traverse(arr):
    for i in range(len(arr)):
        print(arr[i], end=" ")
    print()

# Insertion at position
def insert(arr, pos, value):
    arr.insert(pos, value)
    return arr

# Deletion at position
def delete(arr, pos):
    if 0 <= pos < len(arr):
        arr.pop(pos)
    return arr

# Linear Search
def search(arr, target):
    for i in range(len(arr)):
        if arr[i] == target:
            return i
    return -1

# Example usage
print("Original array:", arr)
traverse(arr)
print("After inserting 25 at position 2:", insert(arr, 2, 25))
print("After deleting element at position 3:", delete(arr, 3))
print("Search for 50:", search(arr, 50))''',
            '''// C++ implementation of basic array operations
#include <iostream>
#include <vector>
using namespace std;

// Traversal
void traverse(vector<int>& arr) {
    for (int i = 0; i < arr.size(); i++) {
        cout << arr[i] << " ";
    }
    cout << endl;
}

// Insertion at position
void insert(vector<int>& arr, int pos, int value) {
    arr.insert(arr.begin() + pos, value);
}

// Deletion at position
void deleteElement(vector<int>& arr, int pos) {
    if (pos >= 0 && pos < arr.size()) {
        arr.erase(arr.begin() + pos);
    }
}

// Linear Search
int search(vector<int>& arr, int target) {
    for (int i = 0; i < arr.size(); i++) {
        if (arr[i] == target) return i;
    }
    return -1;
}

int main() {
    vector<int> arr = {10, 20, 30, 40, 50};
    cout << "Original array: ";
    traverse(arr);

    insert(arr, 2, 25);
    cout << "After insertion: ";
    traverse(arr);

    deleteElement(arr, 3);
    cout << "After deletion: ";
    traverse(arr);

    cout << "Search for 50: " << search(arr, 50) << endl;
    return 0;
}''',
            '''// Java implementation of basic array operations
import java.util.ArrayList;

public class ArrayOperations {
    // Traversal
    static void traverse(ArrayList<Integer> arr) {
        for (int i = 0; i < arr.size(); i++) {
            System.out.print(arr.get(i) + " ");
        }
        System.out.println();
    }

    // Insertion at position
    static void insert(ArrayList<Integer> arr, int pos, int value) {
        arr.add(pos, value);
    }

    // Deletion at position
    static void delete(ArrayList<Integer> arr, int pos) {
        if (pos >= 0 && pos < arr.size()) {
            arr.remove(pos);
        }
    }

    // Linear Search
    static int search(ArrayList<Integer> arr, int target) {
        for (int i = 0; i < arr.size(); i++) {
            if (arr.get(i) == target) return i;
        }
        return -1;
    }

    public static void main(String[] args) {
        ArrayList<Integer> arr = new ArrayList<>();
        arr.add(10); arr.add(20); arr.add(30); arr.add(40); arr.add(50);

        System.out.print("Original: ");
        traverse(arr);

        insert(arr, 2, 25);
        System.out.print("After insertion: ");
        traverse(arr);
    }
}''',
            '''// JavaScript implementation of basic array operations

// Creating an array
let arr = [10, 20, 30, 40, 50];

// Traversal
function traverse(arr) {
    for (let i = 0; i < arr.length; i++) {
        process.stdout.write(arr[i] + " ");
    }
    console.log();
}

// Insertion at position
function insert(arr, pos, value) {
    arr.splice(pos, 0, value);
    return arr;
}

// Deletion at position
function deleteElement(arr, pos) {
    if (pos >= 0 && pos < arr.length) {
        arr.splice(pos, 1);
    }
    return arr;
}

// Linear Search
function search(arr, target) {
    for (let i = 0; i < arr.length; i++) {
        if (arr[i] === target) return i;
    }
    return -1;
}

console.log("Original:", arr);
traverse(arr);
console.log("After insert:", insert(arr, 2, 25));
console.log("After delete:", deleteElement(arr, 3));
console.log("Search 50:", search(arr, 50));''',
            None,
            'O(n) for traversal, O(1) for access',
            'O(n)',
            142, 5840
        ),
        (
            'Linked List - Introduction and Implementation',
            'linked-list-introduction-implementation',
            1, 'Easy',
            '''<p>A <strong>linked list</strong> is a linear data structure in which elements are not stored at contiguous memory locations. The elements in a linked list are linked using pointers.</p>

<h2>Why Linked Lists?</h2>
<p>Arrays have the following limitations:</p>
<ul>
<li>Fixed size - must know upper limit in advance</li>
<li>Insertion/deletion is expensive (shifting required)</li>
</ul>

<h2>Types of Linked Lists</h2>
<ul>
<li><strong>Singly Linked List</strong> - each node has data and a pointer to the next node</li>
<li><strong>Doubly Linked List</strong> - each node has pointers to both next and previous nodes</li>
<li><strong>Circular Linked List</strong> - last node points back to the first node</li>
</ul>

<h2>Advantages over Arrays</h2>
<ul>
<li>Dynamic size</li>
<li>Ease of insertion/deletion - O(1) at head</li>
</ul>

<h2>Disadvantages</h2>
<ul>
<li>No random access - must traverse from head</li>
<li>Extra memory for pointers</li>
<li>Not cache friendly</li>
</ul>''',
            '''# Python implementation of Singly Linked List

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def insert_at_beginning(self, data):
        new_node = Node(data)
        new_node.next = self.head
        self.head = new_node

    def insert_at_end(self, data):
        new_node = Node(data)
        if not self.head:
            self.head = new_node
            return
        current = self.head
        while current.next:
            current = current.next
        current.next = new_node

    def delete_node(self, key):
        current = self.head
        if current and current.data == key:
            self.head = current.next
            return
        prev = None
        while current and current.data != key:
            prev = current
            current = current.next
        if current:
            prev.next = current.next

    def search(self, key):
        current = self.head
        while current:
            if current.data == key:
                return True
            current = current.next
        return False

    def display(self):
        current = self.head
        while current:
            print(current.data, end=" -> ")
            current = current.next
        print("None")

# Example usage
ll = LinkedList()
ll.insert_at_end(10)
ll.insert_at_end(20)
ll.insert_at_end(30)
ll.insert_at_beginning(5)
ll.display()  # 5 -> 10 -> 20 -> 30 -> None
ll.delete_node(20)
ll.display()  # 5 -> 10 -> 30 -> None
print("Search 10:", ll.search(10))  # True''',
            '''// C++ implementation of Singly Linked List
#include <iostream>
using namespace std;

struct Node {
    int data;
    Node* next;
    Node(int d) : data(d), next(nullptr) {}
};

class LinkedList {
    Node* head;
public:
    LinkedList() : head(nullptr) {}

    void insertAtBeginning(int data) {
        Node* newNode = new Node(data);
        newNode->next = head;
        head = newNode;
    }

    void insertAtEnd(int data) {
        Node* newNode = new Node(data);
        if (!head) { head = newNode; return; }
        Node* curr = head;
        while (curr->next) curr = curr->next;
        curr->next = newNode;
    }

    void deleteNode(int key) {
        Node* curr = head;
        if (curr && curr->data == key) {
            head = curr->next;
            delete curr;
            return;
        }
        Node* prev = nullptr;
        while (curr && curr->data != key) {
            prev = curr;
            curr = curr->next;
        }
        if (curr) {
            prev->next = curr->next;
            delete curr;
        }
    }

    void display() {
        Node* curr = head;
        while (curr) {
            cout << curr->data << " -> ";
            curr = curr->next;
        }
        cout << "NULL" << endl;
    }
};

int main() {
    LinkedList ll;
    ll.insertAtEnd(10);
    ll.insertAtEnd(20);
    ll.insertAtEnd(30);
    ll.insertAtBeginning(5);
    ll.display();
    ll.deleteNode(20);
    ll.display();
    return 0;
}''',
            None, None, None,
            'O(n) for search/traversal, O(1) for insert at head',
            'O(n)',
            98, 4200
        ),
        (
            'Binary Search Tree - Operations and Implementation',
            'binary-search-tree-operations',
            1, 'Medium',
            '''<p>A <strong>Binary Search Tree (BST)</strong> is a node-based binary tree data structure that has the following properties:</p>
<ul>
<li>The left subtree of a node contains only nodes with keys lesser than the node's key</li>
<li>The right subtree of a node contains only nodes with keys greater than the node's key</li>
<li>The left and right subtrees must also be binary search trees</li>
</ul>

<h2>Operations</h2>
<h3>Search</h3>
<p>Start from root, compare with current node, go left or right accordingly.</p>

<h3>Insertion</h3>
<p>Always inserted at leaf. Navigate to proper position and insert.</p>

<h3>Deletion</h3>
<p>Three cases: node with no child, one child, or two children.</p>

<h2>Time Complexity</h2>
<table>
<tr><th>Operation</th><th>Average</th><th>Worst</th></tr>
<tr><td>Search</td><td>O(log n)</td><td>O(n)</td></tr>
<tr><td>Insert</td><td>O(log n)</td><td>O(n)</td></tr>
<tr><td>Delete</td><td>O(log n)</td><td>O(n)</td></tr>
</table>''',
            '''# Python implementation of Binary Search Tree

class Node:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None

class BST:
    def __init__(self):
        self.root = None

    def insert(self, key):
        self.root = self._insert(self.root, key)

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.key:
            node.left = self._insert(node.left, key)
        elif key > node.key:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None or node.key == key:
            return node
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.key)
            self._inorder(node.right, result)

# Example usage
bst = BST()
for val in [50, 30, 70, 20, 40, 60, 80]:
    bst.insert(val)

print("Inorder:", bst.inorder())
print("Search 40:", bst.search(40) is not None)''',
            None, None, None, None,
            'O(log n) average, O(n) worst case',
            'O(n)',
            76, 3600
        ),
        (
            'Hash Table - Implementation and Collision Handling',
            'hash-table-implementation-collision-handling',
            1, 'Medium',
            '''<p>A <strong>Hash Table</strong> is a data structure that implements an associative array abstract data type, a structure that can map keys to values.</p>

<h2>Hash Function</h2>
<p>A hash function converts keys into array indices. A good hash function should:</p>
<ul>
<li>Be deterministic</li>
<li>Distribute keys uniformly</li>
<li>Be efficient to compute</li>
</ul>

<h2>Collision Handling</h2>
<h3>1. Chaining</h3>
<p>Each bucket maintains a linked list of elements that hash to the same index.</p>

<h3>2. Open Addressing</h3>
<p>When collision occurs, probe for next available slot (linear, quadratic, or double hashing).</p>

<h2>Complexity</h2>
<ul>
<li>Average: O(1) for insert, search, delete</li>
<li>Worst: O(n) when all keys hash to same index</li>
</ul>''',
            '''# Python implementation of Hash Table with Chaining

class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)]

    def _hash(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))

    def get(self, key):
        index = self._hash(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        raise KeyError(key)

    def delete(self, key):
        index = self._hash(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                del self.table[index][i]
                return
        raise KeyError(key)

    def display(self):
        for i, bucket in enumerate(self.table):
            if bucket:
                print(f"  Bucket {i}: {bucket}")

# Example
ht = HashTable()
ht.insert("name", "Alice")
ht.insert("age", 25)
ht.insert("city", "NYC")
print("Get name:", ht.get("name"))
ht.display()''',
            None, None, None, None,
            'O(1) average, O(n) worst case',
            'O(n)',
            65, 2900
        ),
        # Algorithms articles
        (
            'Bubble Sort Algorithm',
            'bubble-sort-algorithm',
            2, 'Easy',
            '''<p><strong>Bubble Sort</strong> is the simplest sorting algorithm that works by repeatedly swapping the adjacent elements if they are in wrong order.</p>

<h2>How It Works</h2>
<ol>
<li>Compare adjacent elements, swap if needed</li>
<li>After first pass, largest element is at the end</li>
<li>Repeat for remaining elements</li>
<li>Stop when no swaps occur in a pass</li>
</ol>

<h2>Complexity Analysis</h2>
<ul>
<li><strong>Time:</strong> O(n^2) average and worst, O(n) best (optimized)</li>
<li><strong>Space:</strong> O(1) auxiliary</li>
<li><strong>Stable:</strong> Yes</li>
<li><strong>In-place:</strong> Yes</li>
</ul>

<h2>When to Use</h2>
<p>Bubble sort is mainly used for educational purposes. For real applications, use more efficient algorithms like Merge Sort or Quick Sort.</p>''',
            '''# Python implementation of Bubble Sort

def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        swapped = False
        for j in range(0, n - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr

# Example
arr = [64, 34, 25, 12, 22, 11, 90]
print("Original:", arr)
print("Sorted:", bubble_sort(arr))''',
            '''// C++ implementation of Bubble Sort
#include <iostream>
#include <vector>
using namespace std;

void bubbleSort(vector<int>& arr) {
    int n = arr.size();
    for (int i = 0; i < n - 1; i++) {
        bool swapped = false;
        for (int j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                swap(arr[j], arr[j + 1]);
                swapped = true;
            }
        }
        if (!swapped) break;
    }
}

int main() {
    vector<int> arr = {64, 34, 25, 12, 22, 11, 90};
    bubbleSort(arr);
    for (int x : arr) cout << x << " ";
    return 0;
}''',
            '''// Java implementation of Bubble Sort
public class BubbleSort {
    static void bubbleSort(int[] arr) {
        int n = arr.length;
        for (int i = 0; i < n - 1; i++) {
            boolean swapped = false;
            for (int j = 0; j < n - i - 1; j++) {
                if (arr[j] > arr[j + 1]) {
                    int temp = arr[j];
                    arr[j] = arr[j + 1];
                    arr[j + 1] = temp;
                    swapped = true;
                }
            }
            if (!swapped) break;
        }
    }

    public static void main(String[] args) {
        int[] arr = {64, 34, 25, 12, 22, 11, 90};
        bubbleSort(arr);
        for (int x : arr) System.out.print(x + " ");
    }
}''',
            '''// JavaScript implementation of Bubble Sort
function bubbleSort(arr) {
    let n = arr.length;
    for (let i = 0; i < n - 1; i++) {
        let swapped = false;
        for (let j = 0; j < n - i - 1; j++) {
            if (arr[j] > arr[j + 1]) {
                [arr[j], arr[j + 1]] = [arr[j + 1], arr[j]];
                swapped = true;
            }
        }
        if (!swapped) break;
    }
    return arr;
}

let arr = [64, 34, 25, 12, 22, 11, 90];
console.log("Sorted:", bubbleSort(arr));''',
            None,
            'O(n^2) average, O(n) best (optimized)',
            'O(1)',
            120, 6200
        ),
        (
            'Binary Search Algorithm',
            'binary-search-algorithm',
            2, 'Easy',
            '''<p><strong>Binary Search</strong> is a searching algorithm for finding an element's position in a sorted array. It works by repeatedly dividing the search interval in half.</p>

<h2>Algorithm</h2>
<ol>
<li>Compare target with middle element</li>
<li>If target equals middle, found!</li>
<li>If target is less, search left half</li>
<li>If target is greater, search right half</li>
<li>Repeat until found or interval is empty</li>
</ol>

<h2>Prerequisites</h2>
<p>The array must be sorted for binary search to work.</p>

<h2>Complexity</h2>
<ul>
<li><strong>Time:</strong> O(log n)</li>
<li><strong>Space:</strong> O(1) iterative, O(log n) recursive</li>
</ul>''',
            '''# Python implementation of Binary Search

def binary_search_iterative(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

def binary_search_recursive(arr, target, left, right):
    if left > right:
        return -1
    mid = (left + right) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] < target:
        return binary_search_recursive(arr, target, mid + 1, right)
    else:
        return binary_search_recursive(arr, target, left, mid - 1)

# Example
arr = [2, 3, 4, 10, 40, 50, 60, 70]
target = 10
print(f"Element {target} found at index: {binary_search_iterative(arr, target)}")''',
            None, None, None, None,
            'O(log n)',
            'O(1) iterative, O(log n) recursive',
            95, 5100
        ),
        (
            'Merge Sort - Divide and Conquer',
            'merge-sort-divide-and-conquer',
            2, 'Medium',
            '''<p><strong>Merge Sort</strong> is a Divide and Conquer algorithm. It divides the input array into two halves, recursively sorts them, and then merges the two sorted halves.</p>

<h2>How Merge Sort Works</h2>
<ol>
<li><strong>Divide:</strong> Split array into two halves</li>
<li><strong>Conquer:</strong> Recursively sort each half</li>
<li><strong>Combine:</strong> Merge the two sorted halves</li>
</ol>

<h2>Complexity</h2>
<ul>
<li><strong>Time:</strong> O(n log n) in all cases</li>
<li><strong>Space:</strong> O(n) auxiliary</li>
<li><strong>Stable:</strong> Yes</li>
</ul>

<h2>Advantages</h2>
<ul>
<li>Guaranteed O(n log n) time complexity</li>
<li>Stable sort</li>
<li>Works well for linked lists</li>
</ul>''',
            '''# Python implementation of Merge Sort

def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])

    return merge(left, right)

def merge(left, right):
    result = []
    i = j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Example
arr = [38, 27, 43, 3, 9, 82, 10]
print("Original:", arr)
print("Sorted:", merge_sort(arr))''',
            None, None, None, None,
            'O(n log n) in all cases',
            'O(n)',
            88, 4800
        ),
        (
            'Dynamic Programming - Introduction and Patterns',
            'dynamic-programming-introduction',
            2, 'Hard',
            '''<p><strong>Dynamic Programming (DP)</strong> is an algorithmic paradigm that solves complex problems by breaking them into simpler subproblems, storing the results to avoid redundant computations.</p>

<h2>Key Properties</h2>
<ul>
<li><strong>Optimal Substructure:</strong> Optimal solution can be constructed from optimal solutions of subproblems</li>
<li><strong>Overlapping Subproblems:</strong> Same subproblems are solved multiple times</li>
</ul>

<h2>Approaches</h2>
<h3>1. Top-Down (Memoization)</h3>
<p>Recursive approach with caching of results.</p>

<h3>2. Bottom-Up (Tabulation)</h3>
<p>Iterative approach filling a table from base cases up.</p>

<h2>Classic DP Problems</h2>
<ul>
<li>Fibonacci Numbers</li>
<li>Longest Common Subsequence</li>
<li>0/1 Knapsack</li>
<li>Matrix Chain Multiplication</li>
<li>Coin Change</li>
</ul>''',
            '''# Dynamic Programming examples in Python

# 1. Fibonacci with Memoization (Top-Down)
def fib_memo(n, memo={}):
    if n <= 1:
        return n
    if n not in memo:
        memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

# 2. Fibonacci with Tabulation (Bottom-Up)
def fib_tab(n):
    if n <= 1:
        return n
    dp = [0] * (n + 1)
    dp[1] = 1
    for i in range(2, n + 1):
        dp[i] = dp[i-1] + dp[i-2]
    return dp[n]

# 3. Longest Common Subsequence
def lcs(X, Y):
    m, n = len(X), len(Y)
    dp = [[0] * (n + 1) for _ in range(m + 1)]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])

    return dp[m][n]

# 4. 0/1 Knapsack
def knapsack(W, wt, val, n):
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, W + 1):
            if wt[i-1] <= w:
                dp[i][w] = max(val[i-1] + dp[i-1][w-wt[i-1]], dp[i-1][w])
            else:
                dp[i][w] = dp[i-1][w]

    return dp[n][W]

print("Fibonacci(10):", fib_tab(10))
print("LCS('ABCBDAB', 'BDCAB'):", lcs("ABCBDAB", "BDCAB"))
print("Knapsack:", knapsack(50, [10, 20, 30], [60, 100, 120], 3))''',
            None, None, None, None,
            'Varies by problem',
            'Varies by problem',
            55, 3200
        ),
        # Python articles
        (
            'Python List Comprehension - Complete Guide',
            'python-list-comprehension-guide',
            3, 'Easy',
            '''<p><strong>List comprehension</strong> offers a shorter syntax when you want to create a new list based on the values of an existing list or iterable.</p>

<h2>Syntax</h2>
<pre><code>new_list = [expression for item in iterable if condition]</code></pre>

<h2>Examples</h2>
<h3>Basic List Comprehension</h3>
<p>Create a list of squares:</p>

<h3>With Condition</h3>
<p>Filter elements based on a condition.</p>

<h3>Nested List Comprehension</h3>
<p>Flatten a 2D list or create matrices.</p>

<h2>Advantages</h2>
<ul>
<li>More concise and readable</li>
<li>Generally faster than equivalent for loops</li>
<li>Pythonic way of creating lists</li>
</ul>

<h2>When NOT to Use</h2>
<ul>
<li>Complex logic that reduces readability</li>
<li>When you need multiple statements per iteration</li>
<li>Very long comprehensions (use regular loops)</li>
</ul>''',
            '''# Python List Comprehension Examples

# 1. Basic - squares of numbers
squares = [x**2 for x in range(10)]
print("Squares:", squares)

# 2. With condition - even numbers only
evens = [x for x in range(20) if x % 2 == 0]
print("Evens:", evens)

# 3. String manipulation
words = ["hello", "world", "python"]
upper_words = [w.upper() for w in words]
print("Uppercase:", upper_words)

# 4. Nested comprehension - flatten 2D list
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
flat = [num for row in matrix for num in row]
print("Flattened:", flat)

# 5. Dictionary comprehension
word_lengths = {w: len(w) for w in words}
print("Word lengths:", word_lengths)

# 6. Set comprehension
unique_lengths = {len(w) for w in ["cat", "dog", "fish", "ant"]}
print("Unique lengths:", unique_lengths)

# 7. Conditional expression (ternary)
labels = ["even" if x % 2 == 0 else "odd" for x in range(5)]
print("Labels:", labels)

# 8. Multiple conditions
special = [x for x in range(100) if x % 3 == 0 if x % 5 == 0]
print("Divisible by 3 and 5:", special)''',
            None, None, None, None,
            'O(n)',
            'O(n)',
            110, 4500
        ),
        (
            'Python Decorators - A Complete Guide',
            'python-decorators-complete-guide',
            3, 'Medium',
            '''<p><strong>Decorators</strong> are a powerful and useful tool in Python that allows programmers to modify the behavior of a function or class without permanently modifying it.</p>

<h2>What is a Decorator?</h2>
<p>A decorator is a function that takes another function as argument, adds some functionality, and returns a modified function.</p>

<h2>How Decorators Work</h2>
<p>Functions in Python are first-class objects. They can be:</p>
<ul>
<li>Assigned to variables</li>
<li>Passed as arguments</li>
<li>Returned from functions</li>
</ul>

<h2>Common Use Cases</h2>
<ul>
<li>Logging</li>
<li>Authentication/Authorization</li>
<li>Timing/Performance measurement</li>
<li>Caching (memoization)</li>
<li>Input validation</li>
</ul>''',
            '''# Python Decorators Examples

import time
from functools import wraps

# 1. Basic decorator
def my_decorator(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        print(f"Calling {func.__name__}")
        result = func(*args, **kwargs)
        print(f"Finished {func.__name__}")
        return result
    return wrapper

@my_decorator
def say_hello(name):
    print(f"Hello, {name}!")

say_hello("Alice")

# 2. Timer decorator
def timer(func):
    @wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"{func.__name__} took {end-start:.4f} seconds")
        return result
    return wrapper

@timer
def slow_function():
    time.sleep(0.1)
    return "done"

slow_function()

# 3. Decorator with arguments
def repeat(n):
    def decorator(func):
        @wraps(func)
        def wrapper(*args, **kwargs):
            for _ in range(n):
                result = func(*args, **kwargs)
            return result
        return wrapper
    return decorator

@repeat(3)
def greet(name):
    print(f"Hi {name}")

greet("Bob")

# 4. Class-based decorator
class CountCalls:
    def __init__(self, func):
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"Call #{self.count} to {self.func.__name__}")
        return self.func(*args, **kwargs)

@CountCalls
def add(a, b):
    return a + b

print(add(2, 3))
print(add(4, 5))''',
            None, None, None, None,
            'O(1) for the decorator itself',
            'O(1)',
            72, 3100
        ),
        # Java article
        (
            'Java Collections Framework Overview',
            'java-collections-framework-overview',
            4, 'Medium',
            '''<p>The <strong>Java Collections Framework</strong> provides a set of interfaces and classes to store and manipulate groups of objects.</p>

<h2>Collection Hierarchy</h2>
<ul>
<li><strong>Collection</strong> (interface)
    <ul>
    <li><strong>List</strong> - ordered, allows duplicates (ArrayList, LinkedList)</li>
    <li><strong>Set</strong> - no duplicates (HashSet, TreeSet)</li>
    <li><strong>Queue</strong> - FIFO (PriorityQueue, ArrayDeque)</li>
    </ul>
</li>
<li><strong>Map</strong> (interface) - key-value pairs (HashMap, TreeMap)</li>
</ul>

<h2>When to Use Which?</h2>
<table>
<tr><th>Need</th><th>Use</th></tr>
<tr><td>Fast random access</td><td>ArrayList</td></tr>
<tr><td>Frequent insertions/deletions</td><td>LinkedList</td></tr>
<tr><td>No duplicates</td><td>HashSet</td></tr>
<tr><td>Sorted elements</td><td>TreeSet</td></tr>
<tr><td>Key-value mapping</td><td>HashMap</td></tr>
<tr><td>Sorted keys</td><td>TreeMap</td></tr>
</table>''',
            None, None,
            '''// Java Collections Framework Examples
import java.util.*;

public class CollectionsDemo {
    public static void main(String[] args) {
        // ArrayList
        List<String> list = new ArrayList<>();
        list.add("Python");
        list.add("Java");
        list.add("C++");
        System.out.println("List: " + list);

        // HashSet
        Set<Integer> set = new HashSet<>();
        set.add(1); set.add(2); set.add(3); set.add(2);
        System.out.println("Set: " + set);  // No duplicates

        // HashMap
        Map<String, Integer> map = new HashMap<>();
        map.put("Alice", 90);
        map.put("Bob", 85);
        map.put("Charlie", 92);
        System.out.println("Map: " + map);

        // Iterating
        for (Map.Entry<String, Integer> entry : map.entrySet()) {
            System.out.println(entry.getKey() + ": " + entry.getValue());
        }

        // Sorting
        Collections.sort(list);
        System.out.println("Sorted list: " + list);

        // PriorityQueue (min-heap)
        PriorityQueue<Integer> pq = new PriorityQueue<>();
        pq.add(30); pq.add(10); pq.add(20);
        System.out.println("PQ poll: " + pq.poll());  // 10
    }
}''',
            None, None,
            'Varies by collection type',
            'O(n)',
            60, 2800
        ),
        # Web Development article
        (
            'CSS Flexbox - Complete Guide with Examples',
            'css-flexbox-complete-guide',
            5, 'Easy',
            '''<p><strong>CSS Flexbox</strong> (Flexible Box Layout) is a one-dimensional layout method for arranging items in rows or columns.</p>

<h2>Flex Container Properties</h2>
<ul>
<li><code>display: flex</code> - enables flex context</li>
<li><code>flex-direction</code> - row, row-reverse, column, column-reverse</li>
<li><code>justify-content</code> - alignment along main axis</li>
<li><code>align-items</code> - alignment along cross axis</li>
<li><code>flex-wrap</code> - wrap items or not</li>
<li><code>gap</code> - space between items</li>
</ul>

<h2>Flex Item Properties</h2>
<ul>
<li><code>flex-grow</code> - how much item grows relative to others</li>
<li><code>flex-shrink</code> - how much item shrinks</li>
<li><code>flex-basis</code> - default size before growing/shrinking</li>
<li><code>align-self</code> - override container alignment</li>
<li><code>order</code> - change visual order</li>
</ul>

<h2>Common Patterns</h2>
<h3>Centering</h3>
<pre><code>.container {
    display: flex;
    justify-content: center;
    align-items: center;
}</code></pre>

<h3>Navigation Bar</h3>
<pre><code>.nav {
    display: flex;
    justify-content: space-between;
}</code></pre>''',
            None, None, None,
            '''// CSS Flexbox examples (CSS-in-JS style)

// 1. Center an element
const centered = {
    display: "flex",
    justifyContent: "center",
    alignItems: "center",
    height: "100vh"
};

// 2. Navigation bar
const navbar = {
    display: "flex",
    justifyContent: "space-between",
    alignItems: "center",
    padding: "1rem 2rem"
};

// 3. Card grid that wraps
const cardGrid = {
    display: "flex",
    flexWrap: "wrap",
    gap: "1rem"
};

const card = {
    flex: "1 1 300px",  // grow, shrink, basis
    maxWidth: "400px"
};

// 4. Holy Grail Layout
const holyGrail = {
    display: "flex",
    flexDirection: "column",
    minHeight: "100vh"
};

const main = {
    display: "flex",
    flex: "1"
};

const sidebar = { flex: "0 0 200px" };
const content = { flex: "1" };

console.log("Flexbox patterns loaded");''',
            None,
            'N/A (CSS layout)',
            'N/A',
            85, 3900
        ),
        # Database article
        (
            'SQL JOIN Operations Explained',
            'sql-join-operations-explained',
            6, 'Easy',
            '''<p><strong>SQL JOINs</strong> are used to combine rows from two or more tables based on a related column between them.</p>

<h2>Types of JOINs</h2>

<h3>1. INNER JOIN</h3>
<p>Returns records that have matching values in both tables.</p>

<h3>2. LEFT JOIN (LEFT OUTER JOIN)</h3>
<p>Returns all records from the left table and matched records from the right table.</p>

<h3>3. RIGHT JOIN (RIGHT OUTER JOIN)</h3>
<p>Returns all records from the right table and matched records from the left table.</p>

<h3>4. FULL OUTER JOIN</h3>
<p>Returns all records when there is a match in either left or right table.</p>

<h3>5. CROSS JOIN</h3>
<p>Returns the Cartesian product of both tables.</p>

<h3>6. SELF JOIN</h3>
<p>A table is joined with itself.</p>

<h2>Performance Tips</h2>
<ul>
<li>Index the join columns</li>
<li>Use INNER JOIN when possible (faster than OUTER)</li>
<li>Avoid joining on computed columns</li>
</ul>''',
            '''# SQL JOIN examples (using SQLite with Python)
import sqlite3

# Setup example database
conn = sqlite3.connect(":memory:")
cursor = conn.cursor()

# Create tables
cursor.execute("""
    CREATE TABLE employees (
        id INTEGER PRIMARY KEY,
        name TEXT,
        dept_id INTEGER
    )
""")

cursor.execute("""
    CREATE TABLE departments (
        id INTEGER PRIMARY KEY,
        name TEXT
    )
""")

# Insert data
cursor.executemany("INSERT INTO employees VALUES (?, ?, ?)", [
    (1, "Alice", 1), (2, "Bob", 2), (3, "Charlie", 1),
    (4, "Diana", 3), (5, "Eve", None)
])

cursor.executemany("INSERT INTO departments VALUES (?, ?)", [
    (1, "Engineering"), (2, "Marketing"), (3, "Sales"), (4, "HR")
])

# INNER JOIN
print("INNER JOIN:")
for row in cursor.execute("""
    SELECT e.name, d.name as dept
    FROM employees e
    INNER JOIN departments d ON e.dept_id = d.id
"""):
    print(f"  {row[0]} - {row[1]}")

# LEFT JOIN
print("\\nLEFT JOIN:")
for row in cursor.execute("""
    SELECT e.name, d.name as dept
    FROM employees e
    LEFT JOIN departments d ON e.dept_id = d.id
"""):
    print(f"  {row[0]} - {row[1]}")

conn.close()''',
            None, None, None, None,
            'Depends on indexes and join type',
            'O(n*m) worst, O(n+m) with indexes',
            78, 3400
        ),
    ]

    for art in articles:
        db.execute(
            '''INSERT INTO articles (title, slug, category_id, difficulty, content,
               code_python, code_cpp, code_java, code_javascript, code_csharp,
               time_complexity, space_complexity, likes, views)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            art
        )

    # ============================================================
    # RELATED ARTICLES
    # ============================================================
    related_articles = [
        (1, 2), (1, 3), (1, 4),   # Array related to LinkedList, BST, Hash
        (2, 1), (2, 3),           # LinkedList related to Array, BST
        (3, 1), (3, 2), (3, 4),   # BST related to Array, LinkedList, Hash
        (5, 6), (5, 7),           # BubbleSort related to BinarySearch, MergeSort
        (6, 5), (6, 7),           # BinarySearch related to BubbleSort, MergeSort
        (7, 5), (7, 6), (7, 8),   # MergeSort related to BubbleSort, BinarySearch, DP
    ]
    db.executemany(
        'INSERT INTO related_articles (article_id, related_article_id) VALUES (?, ?)',
        related_articles
    )

    # ============================================================
    # COMMENTS
    # ============================================================
    comments = [
        (1, 'coder123', 'Great explanation of arrays! Very helpful for beginners.', 5),
        (1, 'dev_student', 'Can you also cover dynamic arrays in more detail?', 2),
        (1, 'algo_master', 'Nice article. Would love to see more examples with 2D arrays.', 3),
        (2, 'python_lover', 'The implementation is very clean. Thanks!', 4),
        (2, 'newbie_dev', 'Finally I understand linked lists!', 6),
        (3, 'tree_expert', 'Good BST guide. Consider adding AVL tree comparison.', 2),
        (5, 'sort_fan', 'Simple and clear explanation of bubble sort.', 3),
        (7, 'student_2024', 'Merge sort always confused me, but this helped a lot!', 7),
        (8, 'dp_lover', 'DP is still hard but this gives a good foundation.', 4),
        (9, 'py_beginner', 'List comprehensions are so elegant!', 5),
    ]
    db.executemany(
        'INSERT INTO comments (article_id, username, content, likes) VALUES (?, ?, ?, ?)',
        comments
    )

    # ============================================================
    # PROBLEMS
    # ============================================================
    problems = [
        (
            'Two Sum',
            'two-sum',
            'Easy',
            152340, 49.5,
            'Given an array of integers nums and an integer target, return indices of the two numbers such that they add up to target. You may assume that each input would have exactly one solution, and you may not use the same element twice.',
            'An array nums of n integers and a target integer.',
            'Return indices of the two numbers that add up to target.',
            'nums = [2, 7, 11, 15], target = 9',
            '[0, 1]',
            'Because nums[0] + nums[1] = 2 + 7 = 9, we return [0, 1].',
            '2 <= nums.length <= 10^4\n-10^9 <= nums[i] <= 10^9\n-10^9 <= target <= 10^9',
            'Array,Hash Table',
            'Amazon,Google,Facebook',
            1
        ),
        (
            'Reverse Linked List',
            'reverse-linked-list',
            'Easy',
            98450, 62.3,
            'Given the head of a singly linked list, reverse the list, and return the reversed list.',
            'Head of a singly linked list.',
            'Head of the reversed linked list.',
            'head = [1, 2, 3, 4, 5]',
            '[5, 4, 3, 2, 1]',
            'Reverse all the pointers in the linked list.',
            'The number of nodes: [0, 5000]\n-5000 <= Node.val <= 5000',
            'Linked List,Recursion',
            'Amazon,Microsoft,Apple',
            1
        ),
        (
            'Maximum Subarray',
            'maximum-subarray',
            'Medium',
            134200, 42.8,
            'Given an integer array nums, find the subarray with the largest sum, and return its sum.',
            'An integer array nums.',
            'The largest sum of a contiguous subarray.',
            'nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]',
            '6',
            'The subarray [4, -1, 2, 1] has the largest sum = 6.',
            '1 <= nums.length <= 10^5\n-10^4 <= nums[i] <= 10^4',
            'Array,Dynamic Programming,Divide and Conquer',
            'Amazon,Google,Microsoft,LinkedIn',
            1
        ),
        (
            'Merge Two Sorted Lists',
            'merge-two-sorted-lists',
            'Easy',
            112300, 58.7,
            'You are given the heads of two sorted linked lists list1 and list2. Merge the two lists into one sorted list. The list should be made by splicing together the nodes of the first two lists.',
            'Heads of two sorted linked lists.',
            'Head of the merged sorted linked list.',
            'list1 = [1, 2, 4], list2 = [1, 3, 4]',
            '[1, 1, 2, 3, 4, 4]',
            'Merge the two sorted lists node by node.',
            'The number of nodes in both lists: [0, 50]\n-100 <= Node.val <= 100',
            'Linked List,Recursion',
            'Amazon,Microsoft,Google',
            1
        ),
        (
            'Valid Parentheses',
            'valid-parentheses',
            'Easy',
            145670, 55.2,
            'Given a string s containing just the characters \'(\', \')\', \'{\', \'}\', \'[\' and \']\', determine if the input string is valid. An input string is valid if: Open brackets must be closed by the same type of brackets. Open brackets must be closed in the correct order.',
            'A string s containing parentheses characters.',
            'Return true if valid, false otherwise.',
            's = "()[]{}"',
            'true',
            'All brackets are correctly matched and nested.',
            '1 <= s.length <= 10^4\ns consists of parentheses only',
            'String,Stack',
            'Amazon,Google,Facebook,Bloomberg',
            1
        ),
        (
            'Longest Palindromic Substring',
            'longest-palindromic-substring',
            'Medium',
            87600, 35.4,
            'Given a string s, return the longest palindromic substring in s.',
            'A string s.',
            'The longest palindromic substring.',
            's = "babad"',
            '"bab" or "aba"',
            'Both "bab" and "aba" are valid answers.',
            '1 <= s.length <= 1000\ns consist of only digits and English letters.',
            'String,Dynamic Programming',
            'Amazon,Microsoft,Google',
            0
        ),
        (
            'Climbing Stairs',
            'climbing-stairs',
            'Easy',
            167800, 71.2,
            'You are climbing a staircase. It takes n steps to reach the top. Each time you can either climb 1 or 2 steps. In how many distinct ways can you climb to the top?',
            'An integer n representing the number of steps.',
            'Number of distinct ways to climb to the top.',
            'n = 3',
            '3',
            'There are three ways: 1+1+1, 1+2, 2+1.',
            '1 <= n <= 45',
            'Dynamic Programming,Math,Memoization',
            'Amazon,Google,Apple',
            1
        ),
        (
            'Binary Tree Level Order Traversal',
            'binary-tree-level-order-traversal',
            'Medium',
            95400, 45.6,
            'Given the root of a binary tree, return the level order traversal of its nodes values (i.e., from left to right, level by level).',
            'Root of a binary tree.',
            'Level order traversal as a list of lists.',
            'root = [3, 9, 20, null, null, 15, 7]',
            '[[3], [9, 20], [15, 7]]',
            'Each level is collected left to right.',
            'The number of nodes: [0, 2000]\n-1000 <= Node.val <= 1000',
            'Tree,BFS,Binary Tree',
            'Amazon,Microsoft,Facebook',
            0
        ),
        (
            'Coin Change',
            'coin-change',
            'Medium',
            78900, 38.9,
            'You are given an integer array coins representing coins of different denominations and an integer amount representing a total amount of money. Return the fewest number of coins needed to make up that amount. If impossible, return -1.',
            'Array of coin denominations and a target amount.',
            'Minimum number of coins needed, or -1.',
            'coins = [1, 5, 10, 25], amount = 30',
            '2',
            'Use one 25-cent coin and one 5-cent coin = 30 cents.',
            '1 <= coins.length <= 12\n1 <= coins[i] <= 2^31 - 1\n0 <= amount <= 10^4',
            'Array,Dynamic Programming,BFS',
            'Amazon,Google,Microsoft,Apple',
            0
        ),
        (
            'Trapping Rain Water',
            'trapping-rain-water',
            'Hard',
            65200, 28.4,
            'Given n non-negative integers representing an elevation map where the width of each bar is 1, compute how much water it can trap after raining.',
            'Array of non-negative integers representing heights.',
            'Total units of trapped rain water.',
            'height = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]',
            '6',
            'Water is trapped between the bars at various levels.',
            'n == height.length\n1 <= n <= 2 * 10^4\n0 <= height[i] <= 10^5',
            'Array,Two Pointers,Dynamic Programming,Stack',
            'Amazon,Google,Goldman Sachs,Microsoft',
            0
        ),
    ]

    for prob in problems:
        db.execute(
            '''INSERT INTO problems (title, slug, difficulty, submissions, accuracy,
               problem_statement, input_format, output_format, sample_input, sample_output,
               explanation, constraints, tags, company_tags, solved)
               VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)''',
            prob
        )

    # ============================================================
    # PROBLEM TAGS
    # ============================================================
    problem_tags = [
        (1, 'Array'), (1, 'Hash Table'),
        (2, 'Linked List'), (2, 'Recursion'),
        (3, 'Array'), (3, 'Dynamic Programming'), (3, 'Divide and Conquer'),
        (4, 'Linked List'), (4, 'Recursion'),
        (5, 'String'), (5, 'Stack'),
        (6, 'String'), (6, 'Dynamic Programming'),
        (7, 'Dynamic Programming'), (7, 'Math'), (7, 'Memoization'),
        (8, 'Tree'), (8, 'BFS'), (8, 'Binary Tree'),
        (9, 'Array'), (9, 'Dynamic Programming'), (9, 'BFS'),
        (10, 'Array'), (10, 'Two Pointers'), (10, 'Dynamic Programming'), (10, 'Stack'),
    ]
    db.executemany(
        'INSERT INTO problem_tags (problem_id, tag) VALUES (?, ?)',
        problem_tags
    )

    db.commit()
    db.close()
    print("Database seeded successfully!")
    print(f"  - {len(categories)} categories")
    print(f"  - {len(articles)} articles")
    print(f"  - {len(comments)} comments")
    print(f"  - {len(problems)} problems")
    print(f"  - {len(problem_tags)} problem tags")


if __name__ == '__main__':
    seed()
