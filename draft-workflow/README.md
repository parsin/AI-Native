# Daroom team workflow — draft pack

*September 2026. Draft for review, not yet adopted.*

This folder is the working draft of **what the team must actually run**. It synthesizes the research in `docs/`, `example-companies/`, `newly-emerges-companies/`, `artifacts/`, `skill-structure/`, and `tech-stack/`. Those folders stay the source notes. This folder is the proposal.

| File | What it is |
| --- | --- |
| [00-overview.md](00-overview.md) | What Daroom must have, in one sitting |
| [01-copy-and-not-copy.md](01-copy-and-not-copy.md) | Summarized Copy / Do not copy from every company study |
| [02-team-workflow.md](02-team-workflow.md) | The operating workflow: stages, gates, roles, two Jira projects |
| [03-repo-structure.md](03-repo-structure.md) | Git topology, Agent Skills layout, `AGENTS.md` |
| [04-artifacts.md](04-artifacts.md) | Named artifacts, homes, writers, consumers |
| [05-story-points.md](05-story-points.md) | Switch DART from time estimates to story points |
| [diagrams/](diagrams/) | Mermaid source plus rendered SVG / PNG / Excalidraw |

## How to read this

1. Read [00-overview.md](00-overview.md) with the diagrams.
2. Use [01-copy-and-not-copy.md](01-copy-and-not-copy.md) as the argument for why the shape is this one and not Shopify, Lovable, or Coinbase.
3. Use [02-team-workflow.md](02-team-workflow.md) as the process people will follow on Monday.
4. Use [03-repo-structure.md](03-repo-structure.md) and [04-artifacts.md](04-artifacts.md) when standing up git and Jira.
5. Use [05-story-points.md](05-story-points.md) when changing DART sprint sizing from hours to points.

Status of the earlier blueprint: still `draft, awaiting approval`. This pack does not replace it. It folds the later research findings into a team-facing version.

## Diagrams

| Diagram | File | Use |
| --- | --- | --- |
| Operating map | [diagrams/operating-map](diagrams/operating-map.mmd) | Seven stages, three gates, learning loop |
| Spec pipeline | [diagrams/spec-pipeline](diagrams/spec-pipeline.mmd) | Agent mesh from intake to MR |
| Product delivery | [diagrams/product-delivery](diagrams/product-delivery.mmd) | DPROD → DART, failure paths |
| Repo topology | [diagrams/repo-topology](diagrams/repo-topology.mmd) | Skills repo vs product repos |
| Artifact flow | [diagrams/artifact-flow](diagrams/artifact-flow.mmd) | What compounds vs what is thrown away |

Mermaid is the source of truth. PNG is for chat and slides. SVG is for docs. `.excalidraw` opens at [excalidraw.com](https://excalidraw.com) (File → Open).
