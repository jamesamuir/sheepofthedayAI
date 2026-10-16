# Decision Log

## 2026-10-02

| Decision | Choice | Reason |
| --- | --- | --- |
| AWS region | us-east-1 | Simple default for CloudFront, ACM, Lambda, and S3 work. |
| DNS | Route 53 | Domain DNS is already managed in AWS. |
| Package manager | pnpm | User preference. |
| Frontend | Vue 3 + TypeScript + Vite | Small, fast static site with strong typing. |
| Backend | Python scheduled Lambda | Good learning fit and no always-running server. |
| Infrastructure | AWS CDK in TypeScript | Learnable IaC with the same language as frontend tooling. |
| Public data pattern | Static S3 manifests via CloudFront | Cheaper and simpler than a public API for read-only content. |
| Visual direction | Cozy storybook x weird internet artifact | Charming, small, slightly strange sheep gallery. |

## 2026-10-04

| Decision | Choice | Reason |
| --- | --- | --- |
| Local frontend data | TypeScript sample module | Lets us build the UI against a realistic shape before S3 manifests exist. |
| Display components | `FeaturedSheep` and `ArchiveSheep` | Separates the current sheep and archive display while keeping state simple. |
| Local placeholder image | Small static SVG in `public` | Keeps the repo lightweight and avoids committing bulky generated images before the provider pipeline exists. |
| Manifest contracts | JSON Schema draft 2020-12 | Can be used by both TypeScript and Python instead of locking the contract to one language. |
| Current manifest shape | Full current sheep metadata | Lets the frontend render today's sheep from one static file and lets the generator publish it last. |
| Archive manifest shape | Smaller list of sheep summaries | Keeps the archive lightweight while preserving enough data for gallery cards. |
| Frontend state | Pinia store | User requested Pinia; the store owns loading/error/gallery state while display components stay prop-based. |
| Contract validation | Ajv in the contracts package | Makes JSON Schema checks executable from the Node workspace before Python generation exists. |

## 2026-10-05

| Decision | Choice | Reason |
| --- | --- | --- |
| Generator Python version | Python 3.11+ | Matches the local installed toolchain and remains suitable for AWS Lambda. |
| Timezone data | `tzdata` package dependency | Ensures `zoneinfo.ZoneInfo("America/New_York")` works reliably on Windows and Lambda-like environments. |
| Artifact keys | Date-partitioned immutable images plus stable manifest keys | Retries for the same date target predictable objects, while the frontend can always read fixed manifest paths. |

## Open Decisions

| Topic | Notes |
| --- | --- |
| Exact domain name | Still needs to be recorded. |
| Image provider | Tentatively OpenAI behind a Python interface; final choice after provider checkpoint. |
