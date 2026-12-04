# Enterprise AI Software Factory capstone

[Target architecture](../docs/architecture/software-factory.md) · [Release gates](../docs/release-criteria.md)

Build one product: intake → permission-aware discovery → evidence-backed plan → isolated implementation → tests/policy review → approved draft PR. No autonomous merge or production deployment.

Only Week 1 intake is implemented in `src/fde_lab`. The following are planned responsibilities, not implemented services. Keep code together until independent deployment or multiple real consumers justify a split.

| Area | Planned responsibility | First week |
|---|---|---|
| apps | Customer interface and human approval view | 5 |
| services | Ingestion, retrieval, bounded workflow and scoped write broker | 3–6 |
| packages | Shared contracts when two real consumers exist | As needed |
| infrastructure | AWS staging, identity, secrets, network and observability | 8 |
| evaluations | Synthetic fixtures, held-out labels and promotion evidence | 1, expanded 7 |

## Milestones
1. Week 2: reliable intake and baseline comparison.
2. Week 4: read-only discovery with citations and access checks.
3. Week 6: restartable workflow and approved sandbox draft PR.
4. Week 8: evaluated staging deployment and recovery evidence.
5. Week 11: measured customer/simulated pilot with limitations disclosed.
6. Week 12: reproducible portfolio and demo showing success and failure.
