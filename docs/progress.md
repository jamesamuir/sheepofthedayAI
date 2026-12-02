# Progress

## Completed

- Initialized Git repository.
- Created first project notes commit.
- Verified AWS caller identity with `aws sts get-caller-identity`.
- Fixed project notes filename.
- Added initial decision log and progress checklist.
- Created pnpm monorepo foundation.
- Scaffolded Vue 3 + TypeScript + Vite frontend.
- Verified the frontend build with `pnpm --filter ./apps/web build`.
- Added local sheep sample data.
- Added featured sheep and archive display components.
- Replaced the Vite starter styling with the first sheep gallery styling.
- Defined shared JSON Schema contracts for current and archive manifests.
- Added sample current and archive manifests.
- Committed the shared manifest contract checkpoint.
- Loaded frontend sheep data from local manifest-shaped sample data.
- Preserved the existing component data shape through the `sampleSheep.ts` adapter.
- Installed Pinia for frontend state management.
- Added a sheep gallery store for loading, empty, and error state.
- Removed tracked `node_modules` metadata from Git.
- Added JSON Schema validation tooling for contract samples.
- Verified current and archive sample manifests against their schemas.
- Created the Python generator package foundation.
- Added Eastern-time publication date handling.
- Added initial date tests for timezone conversion and naive datetime rejection.
- Expanded the structured sheep trait catalog.
- Added deterministic trait selection tests.
- Added safe, bounded image prompt construction and tests.
- Added Python manifest metadata builders for current and archive entries.
- Added manifest metadata tests for UTC timestamps and contract shape.
- Added mocked image-provider interface and tests.
- Added local generation orchestration using dates, traits, prompts, manifests, and the mock provider.
- Added orchestration tests for complete output and same-date determinism.
- Added deterministic artifact key generation for images, manifests, metadata, and idempotency markers.
- Added artifact key tests for date partitioning and extension normalization.
- Added local publication plan assembly in the generator.
- Added publication plan tests for safe ordering, image bytes, JSON bytes, and current-manifest ordering.
- Added local filesystem publication dry run.
- Added local publish tests for artifact count, nested files, image bytes, and JSON manifests.
- Added a local generator CLI entry point.
- Verified `sheep-generate` writes dry-run artifacts to `.local-output`.
- Added frontend loading from static manifest files.
- Verified the frontend manifest-loading build with `pnpm --filter ./apps/web build`.
- Scaffolded the AWS CDK TypeScript infrastructure package.
- Pointed CDK at the sheep-specific static site stack entry point.
- Added a private S3 site bucket with public access blocked, S3-managed encryption, and HTTPS-only access.
- Verified the CDK stack synthesizes with `pnpm cdk synth`.

## Current Checkpoint

- Add CloudFront in front of the private S3 site bucket.

## Next

- Grant CloudFront read access to the private S3 bucket.
- Deploy the Vue build artifacts to the site bucket.
- Add generated sheep artifact publication to S3 after static hosting is stable.
- Add an AI image provider behind the existing generator provider interface after the mock AWS path works.

## Blocked

- None for the current checkpoint.

## Open Items

- Record the exact production domain name before the DNS checkpoint.
