Permutation Distance Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Permutation Distance

Consider a permutation P=(p1,p2,...,pn)P = (p\_1, p\_2, ..., p\_n)P=(p1​,p2​,...,pn​) of numbers {1,2,...,n}\{1, 2, ... , n\}{1,2,...,n}. Let us construct a graph G(P)G(P)G(P) with nnn vertices as follows: if i,j∈{1,...,n}i, j \in \{1, ..., n\}i,j∈{1,...,n} and i<ji < ji<j, then an undirected edge (i,j)(i, j)(i,j) is present in G(P)G(P)G(P) if and only if pi<pjp\_i < p\_jpi​<pj​.

Given a permutation PPP, answer several queries of the form "what is the shortest length of a path between uuu and vvv in G(P)G(P)G(P)?". If there is no path between uuu and vvv, report so.

### Input Format

* The first line contains a single integer TTT denoting the number of test cases. TTT test case descriptions follow.
* Each test case description starts with a line containing two integers, nnn and qqq, denoting the length of the permutation PPP and the number of queries respectively.
* The next line contains nnn distinct integers p1,...,pnp\_1, ..., p\_np1​,...,pn​ denoting the permutation PPP.
* The following qqq lines describe queries. The iii-th of these lines contains two integers uiu\_iui​ and viv\_ivi​ denoting parameters of the iii-th query.

### Output Format

* Print answers for all queries in order of appearance in the input, one per line.
* If there is no path between uiu\_iui​ and viv\_ivi​, print −1-1−1 as the answer for the iii-th query. Otherwise, print a single integer denoting the shortest length of a path between uiu\_iui​ and viv\_ivi​.

### Constraints

* 1≤T≤1051 \leq T \leq 10^51≤T≤105
* 1≤n,q≤1051 \leq n, q \leq 10^51≤n,q≤105
* 1≤pi≤n1 \leq p\_i \leq n1≤pi​≤n
* p1,...,pnp\_1, ..., p\_np1​,...,pn​ forms a permutation of {1,2,...,n}\{1, 2, ... , n\}{1,2,...,n}
* 1≤ui,vi≤n1 \leq u\_i, v\_i \leq n1≤ui​,vi​≤n
* The sum of all nnn in a test file does not exceed 5⋅1055 \cdot 10^55⋅105
* The sum of all qqq in a test file does not exceed 5⋅1055 \cdot 10^55⋅105

### Sample 1:

Input

Output

```
1
5 4
3 5 2 4 1
1 1
2 3
1 4
4 5
```

```
0
3
1
-1
```

### Explanation:

* In the first query, we can go from 1 to 1 by just staying there, and hence path of length 0.
* In the second query, we can go from the 2 (which has the value p2=5p\_2 = 5p2​=5) to 1, because 1<21 < 21<2 and p1<p2p\_1 < p\_2p1​<p2​. From there, we can go to 4, and from there to 3. This gives us a path of length 3, and is the shortest that we can get.

---

More Info

Time limit3 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[balajiganapath](https://www.codechef.com/users/balajiganapath)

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

1
5 4
3 5 2 4 1
1 1
2 3
1 4
4 5

Visualize Code

RunSubmit