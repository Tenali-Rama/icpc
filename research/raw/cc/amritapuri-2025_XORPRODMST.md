K - XOR Product MST Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### K - XOR Product MST

*Under the BharatNet initiative, the Department of Telecommunications is deploying an indigenous fiber-optic backbone to bridge the digital divide in rural India. In a newly integrated district, nnn villages, indexed from 111 to nnn, are slated for high-speed connectivity. To optimize the deployment of underground cables, engineers have developed a specialized cost model for linking any two villages. The expenditure for laying a connection between village xxx and village yyy is determined by the product of their indices and a "signal-interference coefficient", which is calculated as the bitwise XOR-sum of all village indices in the range from xxx to yyy. To ensure every village is connected to the national grid while keeping the total infrastructure budget as low as possible, the project planners must determine the total weight of the Minimum Spanning Tree for this network. This calculation is essential for delivering e-governance, digital healthcare, and education to the furthest corners of the country.*

---

You are given an integer nnn.

Consider a graph GGG consisting of nnn nodes numbered 1,2,3,…,n1, 2, 3, \ldots, n1,2,3,…,n.

For any two nodes xxx and yyy where 1≤x<y≤n1 \le x < y \le n1≤x<y≤n, there is an undirected edge between them with weight

x⋅y⋅(x⊕(x+1)⊕⋯⊕(y−1)⊕y)x \cdot y \cdot (x \oplus (x + 1) \oplus \cdots \oplus (y - 1) \oplus y)x⋅y⋅(x⊕(x+1)⊕⋯⊕(y−1)⊕y)

where ⊕\oplus⊕ denotes the bitwise XOR operation.

Find the sum of the weights of the minimum spanning tree of GGG.

Since this value might be large, you only need to find it modulo 998 244 353998\,244\,353998244353.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of a single line of input, containing one integer nnn.

### Output Format

For each test case, output a single integer — the sum of the weights of the minimum spanning tree of GGG, modulo 998 244 353998\,244\,353998244353.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 1≤n≤1061 \leq n \leq 10^61≤n≤106
* There is **no constraint** on the sum of nnn across all tests.

### Sample 1:

Input

Output

```
4
1
2
3
34343
```

```
0
6
6
181162958
```

### Explanation:

**Test case 111:** There's a single vertex, the MST has weight 000.

**Test case 222:** There's a single edge with weight 1⋅2⋅(1⊕2)=2⋅3=61\cdot 2 \cdot (1\oplus 2) = 2\cdot 3 = 61⋅2⋅(1⊕2)=2⋅3=6, and the MST consists of this edge.

**Test case 333:** There are three edges:

* (1,2)(1, 2)(1,2) with weight 666
* (1,3)(1, 3)(1,3) with weight 1⋅3⋅(1⊕2⊕3)=3⋅0=01\cdot 3 \cdot (1\oplus 2\oplus 3) = 3\cdot 0 = 01⋅3⋅(1⊕2⊕3)=3⋅0=0
* (2,3)(2, 3)(2,3) with weight 2⋅3⋅(2⊕3)=6⋅1=62\cdot 3\cdot (2\oplus 3) = 6\cdot 1 = 62⋅3⋅(2⊕3)=6⋅1=6.

The MST is obtained by taking the edge (1,3)(1, 3)(1,3) along with any one of the other edges, for a cost of 0+6=60+6 = 60+6=6.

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

4
1
2
3
34343

Visualize Code

RunSubmit