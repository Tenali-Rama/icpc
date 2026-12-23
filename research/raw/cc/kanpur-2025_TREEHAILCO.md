K - Tree Hail Conjecture Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### K - Tree Hail Conjecture

For a tree TTT with nnn vertices, we define the (3n+1)(3n+1)(3n+1) operation as follows:

* Set T1T\_1T1​, T2T\_2T2​, and T3T\_3T3​ to be copies of TTT, rename the nodes of T2T\_2T2​ by adding nnn to each original label, and then rename the nodes of T3T\_3T3​ by adding 2n2n2n to each original label. Then, replace TTT with T1T\_1T1​, T2T\_2T2​, and T3T\_3T3​.
* Add an edge (u1,v1)(u\_1, v\_1)(u1​,v1​) where 1≤u1≤n1 \leq u\_1 \leq n1≤u1​≤n, and n+1≤v1≤2nn+1 \leq v\_1 \leq 2nn+1≤v1​≤2n. You can choose (u1,v1)(u\_1, v\_1)(u1​,v1​) freely.
* Add an edge (u2,v2)(u\_2, v\_2)(u2​,v2​) where n+1≤u2≤2nn+1 \leq u\_2 \leq 2nn+1≤u2​≤2n, and 2n+1≤v2≤3n2n+1 \leq v\_2 \leq 3n2n+1≤v2​≤3n. You can choose (u2,v2)(u\_2, v\_2)(u2​,v2​) freely.
* Add a node labeled 3n+13n+13n+1, and add an edge (3n+1,v3)(3n+1, v\_3)(3n+1,v3​) where 1≤v3≤3n1 \leq v\_3 \leq 3n1≤v3​≤3n. You can choose v3v\_3v3​ freely.

It can be shown that the result of the (3n+1)(3n+1)(3n+1) operation is a tree with 3n+13n+13n+1 vertices.

For a tree TTT, if there exists an edge that results in an equal number of nodes for the two connected components after removing this edge, the tree is called *good*.

---

You are given a tree with nnn vertices.  
You would like to make the tree *good*.

Find the minimum number of times the (3n+1)(3n+1)(3n+1) operation needs to be performed to make the tree good, assuming your choices are optimal.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of multiple lines of input.
  + The first line of each test case contains a single integer nnn — the number of vertices in the given tree.
  + The next n−1n-1n−1 lines describe the edges of the tree. The iii-th of these n−1n-1n−1 lines contains two space-separated integers uiu\_iui​ and viv\_ivi​, denoting an edge between uiu\_iui​ and viv\_ivi​.

### Output Format

For each test case, output a single integer representing the minimum number of operations to make the tree good.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 1≤n≤2⋅1051 \leq n \leq 2\cdot 10^51≤n≤2⋅105
* 1≤ui,vi≤n1 \leq u\_i, v\_i \leq n1≤ui​,vi​≤n
* The input edges describe a tree on the vertex set {1,2,…,n}\{1, 2, \ldots, n\}{1,2,…,n}.
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
3
2
1 2
1
6
1 2
1 3
1 4
2 5
3 6
```

```
0
1
2
```

### Explanation:

**Test case 111:** The tree is already good, so the answer is 000.

**Test case 222:** The minimum number of operations to make the tree good is 111. The following is a possible scheme.

![](https://cdn-bucket-public.s3.us-east-1.amazonaws.com/download/Contest+images/ICPC2025/01.png)

The original tree T.\text{\small The original tree } T.The original tree T.

![](https://cdn-bucket-public.s3.us-east-1.amazonaws.com/download/Contest+images/ICPC2025/02.png)

Tis replaced by trees T1,T2, and T3T \text{\small is replaced by trees } T\_1, T\_2, \text{ and } T\_3Tis replaced by trees T1​,T2​, and T3​

![](https://cdn-bucket-public.s3.us-east-1.amazonaws.com/download/Contest+images/ICPC2025/03.png)

You choose edges (1,2)and (2,3).\text{\small You choose edges } (1, 2) \text{\small and } (2, 3).You choose edges (1,2)and (2,3).

![](https://cdn-bucket-public.s3.us-east-1.amazonaws.com/download/Contest+images/ICPC2025/04.png)

A node labeled 4 is added; you choose the edge (4,1). Now the tree is good.\text{\small A node labeled } 4 \text{\small \ is added; you choose the edge } (4,1)\text{\small. Now the tree is good.}A node labeled 4 is added; you choose the edge (4,1). Now the tree is good.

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

3
2
1 2
1
6
1 2
1 3
1 4
2 5
3 6

Visualize Code

RunSubmit