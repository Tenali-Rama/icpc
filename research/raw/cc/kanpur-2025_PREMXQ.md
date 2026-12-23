I - Prefix MEX Equation Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### I - Prefix MEX Equation

Suppose you have two arrays xxx and yyy, both of length mmm. You can perform the following operation however many times you like:

* Choose an index iii (1≤i≤m1 \le i \le m1≤i≤m), and swap xix\_ixi​ with yiy\_iyi​.

The pair of arrays (x,y)(x, y)(x,y) is said to be *good* if it's possible to make their prefix MEX arrays equal by performing several such swaps.

Note that:

* The MEX of a set of integers is the smallest non-negative integer that doesn't appear in the set.  
  For example, MEX([0,1,0])=2,MEX([3,2,1])=0,MEX([0,1,2,1])=3\text{MEX}([0, 1, 0]) = 2, \text{MEX}([3, 2, 1]) = 0, \text{MEX}([0, 1, 2, 1]) = 3MEX([0,1,0])=2,MEX([3,2,1])=0,MEX([0,1,2,1])=3.
* The prefix MEX array of the array xxx is an array ppp, of the same length as xxx, such that pi=MEX([x1,x2,…,xi])p\_i = \text{MEX}([x\_1, x\_2, \ldots, x\_i])pi​=MEX([x1​,x2​,…,xi​]) for each 1≤i≤∣x∣1 \le i \le |x|1≤i≤∣x∣.

---

You're given two arrays aaa and bbb, both of length nnn.

Count the number of pairs (l,r)(l, r)(l,r) such that 1≤l≤r≤n1 \le l \le r \le n1≤l≤r≤n, and the pair of arrays (a[l,r],b[l,r])(a[l,r], b[l,r])(a[l,r],b[l,r]) is *good*.

Here, a[l,r]a[l,r]a[l,r] denotes the subarray [al,al+1,…,ar][a\_l, a\_{l+1}, \ldots, a\_r][al​,al+1​,…,ar​] of aaa, and similarly b[l,r]b[l,r]b[l,r] denotes the subarray [bl,…,br][b\_l, \ldots, b\_r][bl​,…,br​].

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of three lines of input.
  + The first line of each test case contains a single integer nnn — the length of the arrays aaa and bbb.
  + The second line contains nnn space-separated integers a1,a2,…,ana\_1, a\_2, \ldots, a\_na1​,a2​,…,an​.
  + The third line contains nnn space-separated integers b1,b2,…,bnb\_1, b\_2, \ldots, b\_nb1​,b2​,…,bn​.

### Output Format

For each test case, output a single integer — the number of pairs (l,r)(l, r)(l,r) such that 1≤l≤r≤n1 \le l \le r \le n1≤l≤r≤n, and the pair of arrays (a[l,r],b[l,r])(a[l,r], b[l,r])(a[l,r],b[l,r]) is good.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 1≤n≤2⋅1051 \leq n \leq 2\cdot 10^51≤n≤2⋅105
* 0≤ai,bi≤n0 \le a\_i, b\_i \le n0≤ai​,bi​≤n
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
3
4
0 2 1 0
0 1 0 2
3
1 2 1
2 1 1
4
0 0 3 1
2 0 1 1
```

```
2
6
4
```

### Explanation:

**Test case 111:**: The valid pairs are (1,1)(1, 1)(1,1) and (2,2)(2, 2)(2,2).

**Test case 222:** All the pairs are valid.

**Test case 333:** The valid pairs are (2,2)(2, 2)(2,2), (3,3)(3, 3)(3,3), (4,4)(4, 4)(4,4) and (3,4)(3, 4)(3,4).

---

More Info

Time limit4 secs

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
4
0 2 1 0
0 1 0 2
3
1 2 1
2 1 1
4
0 0 3 1
2 0 1 1

Visualize Code

RunSubmit