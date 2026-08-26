# Release integrity

NOID releases bind a human-readable proposition to one deliberately small
machine-readable contract, its synthetic example and the evidence used to
validate the exact tree.

A release requires:

1. an explicit public allowlist;
2. schema, test, demo and link validation;
3. clean-room, provenance, rights and protected-boundary review;
4. a deterministic archive and SHA-256 checksum;
5. review of the rendered repository front door;
6. approval of the exact commit and destination by the project steward; and
7. anonymous verification after public activation.

A passing checker or a Git commit is not release approval. A material change
after review creates a new candidate and reopens the affected gates.

The first public contract remains intentionally small: one work-definition
schema, one fictional team and non-normative Markdown cards. Runtime,
certification and production-enforcement claims remain out of scope.
