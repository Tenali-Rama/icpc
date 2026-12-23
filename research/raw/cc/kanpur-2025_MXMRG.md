E - Merging Maximum Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### E - Merging Maximum

You're given a permutation ppp of {1,2,…,n}\{1, 2, \ldots, n\}{1,2,…,n}.  
That is, ppp is an array of length nnn containing every integer from 111 to nnn exactly once each.

You can perform the following operation on it:

* Choose an index iii (1<i<∣p∣1 < i < |p|1<i<∣p∣).  
  Here, ∣p∣|p|∣p∣ denotes the current length of ppp.
* Set pi=max⁡(pi−1,pi,pi+1)p\_i = \max(p\_{i-1}, p\_i, p\_{i+1})pi​=max(pi−1​,pi​,pi+1​).
* Delete pi−1p\_{i-1}pi−1​ and pi+1p\_{i+1}pi+1​ from ppp. The remaining elements are then re-indexed to start from 111.

For example, if p=[3,1,4,2,5]p = [3, 1, 4, 2, 5]p=[3,1,4,2,5], performing the operation with i=4i = 4i=4 would do the following:

* First, set p4=max⁡(p3,p4,p5)=5p\_4 = \max(p\_3, p\_4, p\_5) = 5p4​=max(p3​,p4​,p5​)=5. So, p=[3,1,4,5,5]p = [3, 1, 4, 5, 5]p=[3,1,4,5,5].
* Then, delete p3p\_3p3​ and p5p\_5p5​.  
  So, p=[3,1,5]p = [3, 1, 5]p=[3,1,5] finally.

Note that each such operation reduces the length of ppp by 222.  
In particular, if the length of ppp is 111 or 222, it cannot be modified by this operation at all.

Find the number of distinct arrays that can be reached by performing this operation zero or more times starting from ppp.  
Since this value might be large, you only need to find it modulo 998 244 353998\,244\,353998244353.

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of two lines of input.
  + The first line of each test case contains a single integer nnn — the length of the permutation.
  + The second line contains nnn space-separated integers p1,p2,…,pnp\_1, p\_2, \ldots, p\_np1​,p2​,…,pn​.

### Output Format

For each test case, output a single integer — the number of arrays that can be reached by performing the operation zero or more times on ppp, modulo 998 244 353998\,244\,353998244353.

### Constraints

* 1≤t≤1051 \leq t \leq 10^51≤t≤105
* 1≤n≤50001 \leq n \leq 50001≤n≤5000
* 1≤pi≤n1 \leq p\_i \leq n1≤pi​≤n
* pi≠pjp\_i \ne p\_jpi​=pj​ for i≠ji \ne ji=j
* The sum of n2n^2n2 over all test cases won't exceed 500025000^250002.

### Sample 1:

Input

Output

```
5
2
2 1
3
2 1 3
5
3 1 4 5 2
10
1 2 3 4 5 6 7 8 9 10
15
5 7 6 12 2 13 10 1 11 4 3 9 14 15 8
```

```
1
2
5
55
365
```

### Explanation:

**Test case 111:** No operations can be performed on ppp.

**Test case 222:** There are two possibilities:

1. Perform no operations. This results in the final array [2,1,3][2, 1, 3][2,1,3].
2. Perform one operation, choosing i=2i = 2i=2. This results in the array [3][3][3].

These are the only reachable arrays.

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

5
2
2 1
3
2 1 3
5
3 1 4 5 2
10
1 2 3 4 5 6 7 8 9 10
15
5 7 6 12 2 13 10 1 11 4 3 9 14 15 8

Visualize Code

RunSubmit