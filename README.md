# EduBridge: Smart School Management System

> Object-oriented analysis and design of a hybrid-learning platform that unifies school administration and online learning.

![EduBridge](assets/banner.png)

## The problem
School systems are often fragmented: manual registration and grading, limited access to lessons, and weak communication between school and home.

## The design
EduBridge brings these into one platform serving 8 actors, from students and parents to accounting and transport.

```mermaid
flowchart LR
  Student & Teacher & Parent & Admin --> E((EduBridge))
  E --> Accounting[Accounting Office] & Registration[Registration Officer] & IT[IT Support] & Transport[Transport Department]
```

## Documentation
| # | Document |
|---|---|
| 1 | [Overview and problem statements](docs/01-overview.md) |
| 2 | [Actors and use cases](docs/02-actors-and-use-cases.md) |
| 3 | [Use case specifications](docs/03-use-case-specifications.md) |
| 4 | [Sequence diagrams](docs/04-sequence-diagrams.md) |
| 5 | [Activity diagrams](docs/05-activity-diagrams.md) |
| 6 | [Class diagram](docs/06-class-diagram.md) |
| 7 | [Data model](docs/07-data-model.md) |

Full report: [EduBridge.pdf](EduBridge.pdf)

## Prototype
A small Python prototype (standard library only) implements role-based login, grade entry and grade viewing.

```bash
python src/edubridge.py                 # demo
python -m unittest discover -s tests    # tests
```

The rest of the system is analysis and design only.

## Author
**Yousef Bitawi**, An-Najah National University  
Supervisor: Dr. Emad Saadah
