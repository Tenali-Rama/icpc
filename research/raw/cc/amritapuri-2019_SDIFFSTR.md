Sufficiently different string Practice Coding Problem


You need to enable JavaScript to run this app.

Difficulty:1520

Expand

[Prev](/problems/null)[Next](/problems/CUTSQRS)

StatementSubmissionsSolutionHelp

---

Learn the building blocks of programming languages

Take our free programming courses and learn to solve problems like these.

[Start Learning](https://www.codechef.com/learn)

### Sufficiently different string

You are teaching students to generate strings consisting of **unique** lowercase Latin characters (a-z). You give an example reference string sss to the students.

You notice that your students just copy-paste the reference string instead of creating their own string. So, you tweak the requirements for strings submitted by the students.

Let us define a function F(s,t)F(s, t)F(s,t) where sss and ttt are strings as the number of characters that are the same in both strings. Note that the position doesn't matter. Here are a few examples of F(s,t)F(s, t)F(s,t):

* F("abc","def")=0F(\text{"abc"}, \text{"def"}) = 0F("abc","def")=0
* F("abc","acb")=3F(\text{"abc"}, \text{"acb"}) = 3F("abc","acb")=3
* F("back","abcd")=3F(\text{"back"}, \text{"abcd"}) = 3F("back","abcd")=3

Now you ask your students to output a string ttt with lowercase unique characters of the same length as sss, such that F(s,t)≤kF(s, t) \leq kF(s,t)≤k where you are also given the value of kkk. If there are multiple such strings, you ask them to output the lexicographically smallest possible string. If no such string is possible, output the string "NOPE" without quotes.

### Input Format

* The first line will contain TTT, the number of test cases. Then the test cases follow.
* Each test case consists of a single line of input, which contains a string sss and an integer kkk.

### Output Format

For each test case, output in a single line the lexicographically smallest string ttt such that F(s,t)≤kF(s, t) \leq kF(s,t)≤k or "NOPE" without quotes if no such string exists.

### Constraints

* 1≤T≤100001 \leq T \leq 100001≤T≤10000
* 1≤1 \leq1≤ length of string sss (∣s∣)≤26(|s|) \leq 26(∣s∣)≤26
* sss only consists of characters aaa to zzz
* There are no repeating characters in sss
* 0≤k≤∣s∣0 \leq k \leq |s|0≤k≤∣s∣

### Sample 1:

Input

Output

```
4
helowrd 0
background 0
abcdefghijklmnopqrstuvwxyz 0
b 1
```

```
abcfgij
efhijlmpqs
NOPE
a
```

### Explanation:

* For the first test case, the string "helowrd" has 7 unique characters. The lexicographically smallest string with 7 unique characters and no overlap with "helowrd" is "abcfgij".
* For the second test case, the string "background" has 10 unique characters. The lexicographically smallest string with 10 unique characters and no overlap with "background" is "efhijlmpqs".
* For the third test case, the string "abcdefghijklmnopqrstuvwxyz" contains all 26 unique lowercase letters, so no other string with 26 unique characters can be formed without overlapping. Hence, the output is "NOPE".
* For the fourth test case, the string "b" has 1 character. The lexicographically smallest string with 1 unique character and at most 1 overlap is "a".

---

More Info

Time limit1 secs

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

4
helowrd 0
background 0
abcdefghijklmnopqrstuvwxyz 0
b 1

Visualize Code

RunSubmit