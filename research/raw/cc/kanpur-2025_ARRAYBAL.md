A - Array Balancing Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### A - Array Balancing

You are given two integer arrays aaa and bbb of the same **even** length nnn, where 0≤ai≤n0 \le a\_i \le n0≤ai​≤n and 0≤bi≤n0 \le b\_i \le n0≤bi​≤n for all iii.

You want to transform array aaa into array bbb using the following operation, which you may apply at most 2⋅n2 \cdot n2⋅n times (possibly zero):

Choose a subset SSS of indices of size exactly n2\frac{n}{2}2n​, that is, S⊆{1,2,…,n}S \subseteq \{1, 2, \ldots, n\}S⊆{1,2,…,n} and ∣S∣=n2|S| = \frac{n}{2}∣S∣=2n​. Then, for every iii from 111 to nnn:

* If i∈Si \in Si∈S, assign ai:=ai+1a\_i := a\_i + 1ai​:=ai​+1.
* If i∉Si \notin Si∈/S, assign ai:=ai−1a\_i := a\_i - 1ai​:=ai​−1.

Determine whether it is possible to transform aaa into bbb using at most 2⋅n2 \cdot n2⋅n operations. If it is possible, you also need to print the operations. You do not need to minimize the number of operations.

It can be proven that if it is possible, you can do it in at most 2⋅n2 \cdot n2⋅n moves. If it is not possible, output −1-1−1.

### Input Format

* The first line contains a single integer ttt, denoting the number of test cases.
* For each test case:
  + The first line contains a single integer nnn, denoting the length of the arrays.
  + The second line contains nnn integers a1,a2,…,ana\_1, a\_2, \ldots, a\_na1​,a2​,…,an​, representing the initial array.
  + The third line contains nnn integers b1,b2,…,bnb\_1, b\_2, \ldots, b\_nb1​,b2​,…,bn​, representing the target array.

### Output Format

For each test case:

If it is not possible to transform aaa into bbb using at most 2⋅n2 \cdot n2⋅n operations, output a single line containing −1-1−1.

Otherwise, output the number of operations kkk (0≤k≤2⋅n0 \le k \le 2 \cdot n0≤k≤2⋅n) on the first line. Then output kkk lines, where the iii-th line contains n2\frac{n}{2}2n​ distinct integers s1,s2,…,sn2s\_1, s\_2, \ldots, s\_{\frac{n}{2}}s1​,s2​,…,s2n​​ (1≤sj≤n1 \le s\_j \le n1≤sj​≤n), the indices in the subset SSS chosen for the iii-th operation, in any order.

If there are multiple valid sequences of operations, you can output any of them.

### Constraints

* 1≤t≤1041 \le t \le 10^41≤t≤104
* 2≤n≤10002 \le n \le 10002≤n≤1000
* nnn is even
* 0≤ai≤n0 \le a\_i \le n0≤ai​≤n
* 0≤bi≤n0 \le b\_i \le n0≤bi​≤n
* The sum of n2n^2n2 over all test cases does not exceed 10610^6106

### Sample 1:

Input

Output

```
3
4
3 1 3 2
3 1 3 2
2
1 1
2 2
4
1 1 2 2
2 2 1 1
```

```
0
-1
1
1 2
```

### Explanation:

**Test case 111:** The arrays are already equal.

**Test case 222:** It can be proven that it is not possible to make both arrays equal.

**Test case 333:** We can select S={1,2}S = \{1, 2\}S={1,2}. After performing one operation, we obtain a=ba = ba=b.

---

More Info

Time limit2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[satyam\_adm](https://www.codechef.com/users/satyam_adm)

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
3 1 3 2
3 1 3 2
2
1 1
2 2
4
1 1 2 2
2 2 1 1

Visualize Code

RunSubmit