G - Penny Pinching Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:NA

Expand

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### G - Penny Pinching

For an array b=[b1,b2,…,bm]b = [b\_1, b\_2, \ldots, b\_{m}]b=[b1​,b2​,…,bm​] of length mmm and a binary string ttt of length ppp such that p<mp < mp<m, we define score(b,t)\text{score}(b, t)score(b,t) as follows.

Iterate i=1,2,…,pi = 1, 2, \ldots, pi=1,2,…,p in order.

* If ti=0t\_i = 0ti​=0, delete b1b\_1b1​ from bbb.
* Otherwise, delete b2b\_2b2​ from bbb.
* The remaining elements are then re-indexed to start from 111.

After all elements of ttt have been processed, bbb will have exactly (m−p)(m - p)(m−p) elements remaining.  
score(b,t)\text{score}(b, t)score(b,t) is defined to be the minimum among these remaining elements.

You would like to have a higher score. To achieve that, you can perform the following operation:

* Choose an index iii and flip tit\_iti​ (i.e. change 000 to 111 and vice versa).

This operation can be done however many times you like (including 000).

After performing all the flip operations you would like, you will receive coins equal to (score(b,t)−k)(\text{score}(b, t) - k)(score(b,t)−k), where kkk denotes the number of flip operations performed.  
Essentially, each flip operation costs one coin.  
Note that score(b,t)\text{score}(b, t)score(b,t) here is computed based on the string ttt after *all* the flips have been applied to it.

We then define f(b,t)f(b, t)f(b,t) to be the maximum number of coins you can receive as a result of performing the above operation optimally, given that you can freely choose the number of flips to perform and the indices to perform them on.

---

You're given an array aaa of length nnn and a binary string sss of length n−1n-1n−1.  
For each i∈[1,n−1]i \in [1, n-1]i∈[1,n−1], compute the value of f(a,s[1,i])f(a, s[1, i])f(a,s[1,i]), where s[1,i]=s1s2…sis[1, i] = s\_1s\_2\ldots s\_is[1,i]=s1​s2​…si​ denotes the prefix of sss of length iii.

Each f(a,s[1,i])f(a, s[1, i])f(a,s[1,i]) value is to be computed independently - that is, for each iii, assume that you start with the initial array aaa and a fresh copy of the string s[1,i]s[1, i]s[1,i].

### Input Format

* The first line of input will contain a single integer ttt, denoting the number of test cases.
* Each test case consists of three lines of input.
  + The first line of each test case contains a single integer nnn — the length of the array aaa.
  + The second line contains nnn space-separated integers a1,…,ana\_1, \ldots, a\_na1​,…,an​.
  + The third line contains a binary string sss of length n−1n-1n−1.

### Output Format

For each test case, output n−1n-1n−1 space-separated integers — the values of f(a,s[1,1])f(a, s[1, 1])f(a,s[1,1]), f(a,s[1,2])f(a, s[1, 2])f(a,s[1,2]), …\ldots…, f(a,s[1,n−1])f(a, s[1, n-1])f(a,s[1,n−1]) in order.

### Constraints

* 1≤t≤2⋅1041 \leq t \leq 2\cdot 10^41≤t≤2⋅104
* 2≤n≤2⋅1052 \leq n \leq 2\cdot 10^52≤n≤2⋅105
* 1≤ai≤1091 \le a\_i \le 10^91≤ai​≤109
* sss is a binary string of length n−1n-1n−1
* The sum of nnn over all test cases won't exceed 2⋅1052\cdot 10^52⋅105.

### Sample 1:

Input

Output

```
4
2
5 8
0
3
9 3 1
01
4
1 4 2 4
010
8
1 5 3 10 6 4 14 9
1100101
```

```
8
1 8
2 4 4
2 3 4 4 8 9 14
```

### Explanation:

**Test case 111:** We have only a=[5,8]a = [5, 8]a=[5,8] and s=0s = \texttt{0}s=0.  
Since s1=0s\_1 = 0s1​=0, the first element of aaa must be deleted, leaving us with a=[8]a = [8]a=[8].  
It's optimal to leave it at this and not do anything.

**Test case 222:** We have a=[9,3,1]a = [9, 3, 1]a=[9,3,1] and s=01s = \texttt{01}s=01.

* For i=1i = 1i=1, we consider the string 0\texttt{0}0.
  + If no flips are performed, the resulting array is [3,1][3, 1][3,1], and we receive 1−0=11-0=11−0=1 coin.
  + If we flip the only character and the string 1\texttt{1}1, the resulting array is [9,1][9, 1][9,1] instead, and we receive 1−1=01-1 = 01−1=0 coins.
  + Performing more than one flip is clearly suboptimal. So, the answer for i=1i = 1i=1 is max⁡(1,0)=1\max(1, 0) = 1max(1,0)=1.
* For i=2i = 2i=2, we consider the string 01\texttt{01}01.
  + Here, it is optimal to spend one operation and turn the string into 11\texttt{11}11.  
    This turns the resulting array into [9][9][9], giving us 9−1=89-1 = 89−1=8 coins which is the largest we can obtain.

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
2
5 8
0
3
9 3 1
01
4
1 4 2 4
010
8
1 5 3 10 6 4 14 9
1100101

Visualize Code

RunSubmit