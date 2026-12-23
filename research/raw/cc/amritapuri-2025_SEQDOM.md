I - Sequence Domination Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### I - Sequence Domination

*As part of the National Smart Grid Mission, engineers at the Power Grid Corporation of India are designing an automated load-shedding protocol for n high-capacity industrial zones. Each zone i is assigned two priority coefficients, ai​ and bi​, ranging from 1 to m. These coefficients represent the indigenous "Efficiency Ratings" of different equipment manufacturers. The power demand in the grid is modeled by a super decreasing sequence v, where each zone's load is so significant that it outweighs the combined demand of all subsequent zones in the hierarchy. To ensure that the "Type-A" manufacturing sector always contributes more to the national grid stability than "Type-B," the ratings must be chosen such that the weighted contribution of a is greater than or equal to b for every possible super decreasing load profile. Your task is to calculate the total number of valid pairs of rating sequences (a,b) that satisfy this strategic requirement, helping the mission control ensure a stable and prioritized energy distribution across the country.*

---

An integer sequence v1,v2,…vnv\_1, v\_2, \ldots v\_nv1​,v2​,…vn​ is called **super decreasing** if vn≥0v\_n \ge 0vn​≥0, and vi≥vi+1+vi+2+…+vnv\_i \geq v\_{i+1} + v\_{i+2} + \ldots + v\_nvi​≥vi+1​+vi+2​+…+vn​ for all 1≤i<n1 \le i < n1≤i<n.

Given positive integers nnn and mmm, find the number of pairs of integer sequences aaa and bbb of length nnn, such that:

1. 1≤ai,bi≤m1 \le a\_i, b\_i \le m1≤ai​,bi​≤m for all 1≤i≤n1 \le i \le n1≤i≤n.
2. For all *super decreasing* sequences vvv of length nnn, ∑i=1naivi≥∑i=1nbivi\displaystyle\sum\_{i=1}^{n} a\_i v\_i \geq \sum\_{i=1}^{n} b\_i v\_ii=1∑n​ai​vi​≥i=1∑n​bi​vi​.

Since the number of pairs of such sequences can be very large, print the number modulo 998 244 353998\,244\,353998244353.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists a single line of input, containing two space-separated integers nnn and mmm.

### Output Format

For each test case, print the number of pairs of integer sequences of length nnn that satisfy the required conditions, modulo 998 244 353998\,244\,353998244353.

### Constraints

* 1≤t≤1001 \leq t \leq 1001≤t≤100
* 1≤n,m≤1001 \leq n, m \leq 1001≤n,m≤100
* The sum of nnn over all test cases won't exceed 100100100.

### Sample 1:

Input

Output

```
4
1 1
2 2
2 1
34 43
```

```
1
10
1
711021868
```

### Explanation:

**Test case 111:** The only possible pair of sequences is ([1],[1])([1], [1])([1],[1]), and it is valid.

**Test case 222:** The following are valid pairs of sequences:

* For b=[1,1]b = [1, 1]b=[1,1], any choice of aaa is valid. There are four possible choices.
* For b=[1,2]b = [1, 2]b=[1,2], valid choices of aaa are [1,2],[2,1],[2,2][1, 2], [2, 1], [2, 2][1,2],[2,1],[2,2].
* For b=[2,1]b = [2, 1]b=[2,1], valid choices of aaa are [2,1],[2,2][2, 1], [2, 2][2,1],[2,2].
* For b=[2,2]b = [2, 2]b=[2,2], the only valid choice of aaa is [2,2][2, 2][2,2].

So, the number of valid pairs of sequences equals 4+3+2+1=104+3+2+1 = 104+3+2+1=10.

---

More Info

Time limit3 secs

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
1 1
2 2
2 1
34 43

Visualize Code

RunSubmit