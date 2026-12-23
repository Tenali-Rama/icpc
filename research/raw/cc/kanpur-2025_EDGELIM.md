C - Edge Elimination Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### C - Edge Elimination

You're given a tree (a simple connected acyclic graph) on nnn vertices.  
The iii-th edge of the tree is between vertices uiu\_iui​ and viv\_ivi​, and has the value wiw\_iwi​ written on it.

Initially, your score is 000.

You can repeatedly perform the following operation:

* Choose an edge (u,v,w)(u, v, w)(u,v,w) that exists in the tree.  
  This is an edge between uuu and vvv with a value of www.
* Add its value www to your score.
* Delete the edge from the tree.
* After deletion, you will be left with two disjoint trees.  
  You must choose to keep one of them and discard the other one.

This process will then repeat until there are no more edges that can be deleted in your tree.

Find the minimum possible final score that can be attained.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains a single integers nnn — the number of vertices in the tree.
  + The next n−1n-1n−1 lines describe the edges. The iii-th of these n−1n-1n−1 lines contains three space-separated integers ui,vi,u\_i, v\_i,ui​,vi​, and wiw\_iwi​, denoting an edge between uiu\_iui​ and viv\_ivi​ with weight wiw\_iwi​.

### Output Format

For each test case, output a single integer — the minimum possible final score that can be attained.

### Constraints

* 1≤t≤3⋅1041 \leq t \leq 3\cdot 10^41≤t≤3⋅104
* 1≤n≤2⋅1051 \leq n \leq 2\cdot 10^51≤n≤2⋅105
* 1≤ui,vi≤n1 \leq u\_i, v\_i \leq n1≤ui​,vi​≤n
* The input edges describe a tree on the vertex set {1,2,…,n}\{1, 2, \ldots, n\}{1,2,…,n}.
* 1≤wi≤1091 \le w\_i \le 10^91≤wi​≤109
* The sum of nnn over all test cases won't exceed 2⋅1052 \cdot 10^52⋅105.

### Sample 1:

Input

Output

```
2
2
1 2 5
3
1 3 8
3 2 4
```

```
5
4
```

### Explanation:

**Test case 111:** There is only one edge, with a weight of 555.

**Test case 222:** Delete the edge between 222 and 333, which has a weight of 444.  
This results in two trees: (1,3)(1, 3)(1,3) with an edge between them, and (2)(2)(2) with no edges.  
We keep the second tree and discard the first; and the process ends since there are now no more edges.  
The final score is 444, and this is optimal.

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[nishank\_adm](https://www.codechef.com/users/nishank_adm)

C++

​

1

2

3

4

5

6

7

8

#include <bits/stdc++.h>

using namespace std;

int main() {

// your code goes here

}

הההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההההה

XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

### Test against Custom Input

2
2
1 2 5
3
1 3 8
3 2 4

Visualize Code

RunSubmit