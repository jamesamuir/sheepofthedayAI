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

## Current Checkpoint

- Commit the frontend manifest adapter checkpoint.

## Next

- Add frontend loading, empty, and error states.
- Add schema validation tooling for contracts.
- Replace local manifest constants with fetched CloudFront/S3 manifests later.

## Blocked

- None for the current checkpoint.

## Open Items

- Record the exact production domain name before the DNS checkpoint.
