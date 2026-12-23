Expected Candies Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:1940

Expand

[Prev](/problems/null)[Next](/problems/CUTSQRS)

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Expected Candies

There are two friends Alice and Bob. They have a packet of nnn candies. They want to split the candies between them, and to do so, they kept them all in a single line. The ithi^{\text{th}}ith candy in the line has a sweetness value of aia\_iai​. They decided to take turns in picking the candies. Alice has the first turn. In a person's turn, they either eat the leftmost candy or the rightmost candy with equal probability.

Can you find the expected value of the sum of sweetness of the candies eaten by Alice?

Your answer is considered correct if its absolute or relative error doesn't exceed 10−610^{-6}10−6.

### Input Format

* The first line will contain TTT, the number of test cases. Then the test cases follow.
* The first line of each test case contains a single integer nnn denoting the number of candies.
* The second line of each test case contains nnn space-separated integers representing a1,a2,a3,…,ana\_1, a\_2, a\_3, \dots, a\_na1​,a2​,a3​,…,an​ respectively.

### Output Format

For each test case, output the expected value of the sum of sweetness of the candies which Alice eats.

### Constraints

* 1≤T≤101 \leq T \leq 101≤T≤10
* 1≤n≤1031 \leq n \leq 10^31≤n≤103
* 1≤ai≤1061 \leq a\_i \leq 10^61≤ai​≤106
* Sum of nnn across all the tests ≤103\leq 10^3≤103

### Sample 1:

Input

Output

```
2
2
1 2
3
1 2 3
```

```
1.500000000000000
4.000000000000000
```

### Explanation:

In the first sample, Alice eats either the first or the second candy with equal probability. Hence, the expected value is (1+2)/2=1.5(1 + 2) / 2 = 1.5(1+2)/2=1.5.

For the second sample, the expected value is 444.

---

More Info

Time limit1 - 2 secs

Memory limit1.5 GB

Source Limit50000 Bytes

---

### Contributors

Author(s)

[teja349](https://www.codechef.com/users/teja349)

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
1 2
3
1 2 3

Visualize Code

RunSubmit