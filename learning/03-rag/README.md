# Week 3: Permission-aware retrieval

[Roadmap](../../ROADMAP.md) · [Progress](../../PROGRESS.md) · [Release gates](../../docs/release-criteria.md)

## Outcome
Repository discovery and evidence-backed answers.

## Learn — 2 hours
Chunking, embeddings, PostgreSQL/pgvector, hybrid retrieval, citations and document freshness.

Use the primary references in [resources](../../docs/resources.md). Record the provider/library version and date when experimenting; the curriculum does not require every framework in the original discussion.

## Build — 4 hours
Index synthetic repository docs with tenant/repository ACL metadata; answer questions using cited retrieved passages.

## Evaluate — 1 hour
Recall@5 >= 0.85 on the labelled set; zero cross-tenant results in the adversarial ACL suite; unsupported answers abstain.

## Customer practice — 1 hour
Ask which sources users trust and who can see each source.

## Reflect and show evidence — 1 hour
Deliver: Retrieval service, 20 question/source labels and ACL tests.

Commit the implementation and evidence; add links to the progress tracker. Write a five-sentence note: customer problem, decision, result, failure, next step. Treat targets as proposed acceptance criteria until validated with a customer. If the gate fails, record the gap before proceeding; never relabel an incomplete control as production-ready.
