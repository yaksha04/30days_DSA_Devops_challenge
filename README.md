<h1 align="center">30 Days DSA &amp; DevOps Challenge</h1>

<p align="center">Data structures and algorithms in Python, alongside notes on DevOps and cloud fundamentals.</p>

<p align="center">
  <img src="https://img.shields.io/badge/DSA-Python-3A3F44?style=flat-square&logo=python&logoColor=white" alt="DSA in Python" />
  <img src="https://img.shields.io/badge/DevOps-Study%20notes-3A3F44?style=flat-square" alt="DevOps study notes" />
</p>

## About

This repository is my record of a 30-day learning challenge: practising data structures and algorithms in Python while studying DevOps fundamentals and tools.

## Progress

The material here was added between April and August 2026. The files are organized by topic rather than by numbered day.

| Collection | Files |
| --- | ---: |
| DSA solutions and implementations | 61 |
| Python and DSA notes | 4 |
| DevOps and cloud notes | 36 |

## DSA

**Notes:** [Python basics](DSA/python_basics.md) · [Strings and functions](DSA/string_functions.md) · [Array basics](DSA/array_basics.md) · [Searching](DSA/searching.md)

| Topic | Focus |
| --- | --- |
| Arrays and two pointers | In-place updates, rotation, subarrays, prefix sums |
| Hashing and strings | Sets, dictionaries, anagrams, sliding windows |
| [Searching](DSA/searching/) and [sorting](DSA/sorting/) | Linear search, binary search, sorting algorithms, merging |
| Math and dynamic programming | Recursion, number properties, iterative dynamic programming |
| [Linked lists](DSA/LINKEDLIST/) | Traversal, reversal, deletion, cycle detection |
| [Stacks](DSA/stack/) | Array and linked-list implementations, balanced parentheses |

<details>
<summary>Browse DSA solutions</summary>

**Arrays and two pointers** — [Rotate array by k](DSA/array_rotation_by_k.py) · [Reverse array](DSA/reverse_array.py) · [Running sum](DSA/runningsum.py) · [Two sum with two pointers](DSA/two_pointers.py) · [Two sum in a sorted array](DSA/2suminsortedarray.py) · [3Sum](DSA/3sum.py) · [Remove duplicates from sorted array](DSA/removeduplicatesinsortedarray.py) · [Remove duplicates II](DSA/Remove_Duplicates_from_Sorted_Array_II.py) · [Move zeroes](DSA/moves_zero.py) · [Sort array by parity](DSA/sortarraybyparity.py) · [Sort array by parity (second version)](DSA/searching/sortbyparity.py) · [Maximum subarray](DSA/maximum_subarray.py) · [Maximum subarray (LeetCode version)](DSA/maximumsubarray.py) · [Best time to buy and sell stock](DSA/besttimetosellstocks.py) · [Best time to buy and sell stock II](timetosellstockpart2.py) · [Product of array except self](productexceptself.py) · [Majority element](DSA/majorityelement.py) · [Missing number](DSA/missing_number.py) · [Kids with the greatest number of candies](DSA/kidsWithCandies.py) · [Numbers smaller than the current number](DSA/smallerNumbersThanCurrent.md) · [Fizz Buzz](DSA/leetcode_412.py)

**Hashing and strings** — [Contains duplicate](DSA/containsduplicate.py) · [Intersection of two arrays](DSA/intersectionofarray.py) · [First unique character](DSA/firstuniquecharinstring.py) · [Group anagrams](DSA/groupanagram.py) · [Longest substring without repeating characters](DSA/lengthOfLongestSubstring.py) · [Length of last word](DSA/lengthoflastword.py) · [Reverse words in a string](DSA/reversewordsinsentences.py) · [Defang an IP address](defangipaddr.py) · [Remove digit to maximize a number](DSA/removedigit.py)

**Searching and sorting** — [Linear search](DSA/searching/linear_search.py) · [Binary search](DSA/searching/binarysearch.py) · [First and last position in sorted array](DSA/searchrange.py) · [Search a 2D matrix](DSA/searching/searchinmatrixoftwodimension.py) · [Koko eating bananas](DSA/searching/koko.py) · [Bubble sort](DSA/sorting/bubblesort.py) · [Insertion sort](DSA/sorting/insertion_sort.py) · [Selection sort](DSA/sorting/selectionsort.py) · [Merge sorted array](DSA/sorting/merge2sortedarray.py)

**Math and dynamic programming** — [Fibonacci](DSA/fibbonacci.py) · [Tribonacci](DSA/tribonacci.py) · [Maximum in generated array](DSA/getmaxgenerated.py) · [Power of two](DSA/powerof2.py) · [Power of three](DSA/powerof3.py) · [Pow(x, n)](DSA/xtothepowern.py) · [Count digits that divide a number](DSA/countdigits.py)

**[Linked lists](DSA/LINKEDLIST/)** — [Add two numbers](DSA/LINKEDLIST/leetcode2.py) · [Remove nth node from end](DSA/LINKEDLIST/leetcode19.py) · [Remove nth node from end (optimal)](DSA/LINKEDLIST/leetcode19optimal.py) · [Rotate list](DSA/LINKEDLIST/leetcode61) · [Remove duplicates from sorted list](DSA/LINKEDLIST/leetcode83.py) · [Detect a cycle](DSA/LINKEDLIST/leetcode141.py) · [Find the start of a cycle](DSA/LINKEDLIST/leetcode142.py) · [Reverse linked list](DSA/LINKEDLIST/leetcode206.py) · [Delete the middle node](DSA/LINKEDLIST/leetcode2095.py) · [Middle of the linked list](DSA/LINKEDLIST/leetcode876.py)

**[Stacks](DSA/stack/)** — [Array-based stack](DSA/stack/basics.py) · [Linked-list-based stack](DSA/stack/basics1.py) · [Balanced parentheses](DSA/stack/valid_paranthesis.py)
</details>

## DevOps and cloud

| Topic | Notes |
| --- | --- |
| **Linux, Bash and Git** | [Linux commands](devops/linux1.md) · [Processes and signals](devops/linux_advance_2.md) · [Bash basics](devops/bashscript.md) · [Advanced Bash](devops/bashscript2.md) · [Git basics](devops/git_revision.md) · [Branching strategies](devops/git_branched.md) · [Merging and rebasing](devops/git_merge.md) · [Advanced Git](devops/advance_git.md) · [Git hooks, bisect and reflog](devops/git_advance.md) |
| **CI/CD and GitOps** | [CI/CD fundamentals](devops/cicd.md) · [Deployment and rollback strategies](devops/CICD_Advance.md) · [GitHub Actions](devops/github_actions.md) · [Jenkins and GitHub Actions](devops/jenkins_github_actions.md) · [Argo CD](devops/ArgoCD.md) |
| **Containers and Kubernetes** | [Docker](devops/docker.md) · [Advanced Docker](devops/docker_advance.md) · [Docker Compose and microservices](devops/docker_depth.md) · [Kubernetes](devops/kubernetes.md) · [Helm](devops/Helm.md) · [Amazon ECS and EKS](devops/ecs_eks.md) |
| **Infrastructure as code** | [Terraform fundamentals](devops/terraform.md) · [Terraform state and modules](devops/terraform_advance.md) · [Advanced Terraform techniques](devops/advance_in_terraform.md) · [Ansible](devops/ansible.md) · [AWS CloudFormation](aws_cloud_formation.md) |
| **Cloud and networking** | [Amazon S3](S3.md) · [AWS Lambda](devops/lambda.md) · [Networking for DevOps](devops/networking_for_devops.md) · [NGINX](devops/NGINX.md) · [Cloud availability and fault tolerance](devops/security_cloud.md) |
| **Monitoring and reliability** | [Amazon CloudWatch](devops/cloud_watch.md) · [DORA metrics](devops/DORA_metrics.md) · [SLA, SLO and alerting](devops/slo+sli+sla.md) · [Benchmarking](devops/Benchmarking.md) |
| **Interview preparation** | [Vagrant and Docker](devops/interview_ques.md) · [Linux and Git](devops/interview_questions_prep1.md) |

## Repository structure

```text
30days_DSA_Devops_challenge/
├── DSA/
│   ├── *.py                 # Array, string, math, and other solutions
│   ├── *.md                 # Notes and one additional solution
│   ├── LINKEDLIST/          # Linked list problems
│   ├── searching/           # Linear and binary search
│   ├── sorting/             # Sorting and merging
│   └── stack/               # Stack implementations and problems
├── devops/                  # DevOps and cloud notes
├── S3.md                    # Amazon S3 notes
├── aws_cloud_formation.md   # AWS CloudFormation notes
├── defangipaddr.py          # Additional DSA solutions
├── productexceptself.py
├── timetosellstockpart2.py
├── product_sum.md
└── README.md
```

## Running the code

Clone the repository and run the commands below from its root. Only Python 3 is required; the solutions use no third-party packages.

```bash
git clone https://github.com/yaksha04/30days_DSA_Devops_challenge.git
cd 30days_DSA_Devops_challenge

python3 DSA/maximum_subarray.py
python3 DSA/stack/basics.py
python3 DSA/stack/valid_paranthesis.py
```

Most solutions define a `Solution` class for LeetCode, where types such as `List` are already available. To try one locally, provide those types and call the method yourself:

```bash
python3 - <<'PY'
from pathlib import Path
from typing import List, Optional

scope = {"List": List, "Optional": Optional}
exec(Path("DSA/containsduplicate.py").read_text(), scope)
print(scope["Solution"]().containsDuplicate([1, 2, 3, 1]))  # True
PY
```

The [linked list solutions](DSA/LINKEDLIST/) also need a `ListNode` definition, shown as a comment at the top of those files. [DSA/LINKEDLIST/leetcode61](DSA/LINKEDLIST/leetcode61) is a Python file without an extension.

The DevOps section contains Markdown notes. Bash, Docker, Terraform, and other tool commands appear as examples inside those notes.

## Topics covered

- **DSA:** In-place array operations, two pointers, hash maps and sets, sliding windows, binary search, sorting, recursion, dynamic programming, linked lists, and stacks.
- **Delivery:** Linux and Bash, Git workflows, CI/CD pipelines, deployment strategies, and GitOps.
- **Infrastructure:** Containers, Kubernetes, Terraform, Ansible, and AWS services.
- **Reliability:** Networking, monitoring, DORA metrics, service level objectives, and fault-tolerant cloud design.

---

<p align="center">
  <a href="https://github.com/yaksha04">Yaksha on GitHub</a> ·
  <a href="https://www.youtube.com/@beyondcloudwithYaksha">Beyond Cloud with Yaksha on YouTube</a>
</p>
