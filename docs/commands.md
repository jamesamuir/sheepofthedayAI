## Clean up local resources : /root directory
Remove-Item -Recurse -Force services/generator/.local-output/images
Remove-Item -Recurse -Force apps/web/public/images

## Manualy generate new sheep  : /root directory
.\services\generator\.venv\Scripts\python.exe -m sheep_generator.cli `
  --output-dir services/generator/.local-output `
  --now 2026-10-05T00:00:00+00:00

## Copy items to client public for visual reconcillation : /root directory
Copy-Item -Recurse -Force services/generator/.local-output/* apps/web/public/

## Move locally generated sheep to vue public for testing : /root directory
Copy-Item -Recurse -Force services/generator/.local-output/* apps/web/public/

## Run from the to overcome folder rewrite errors on CDK synth : /infra directory
pnpm cdk synth --output ../.cdk.out

## Build the client application : /root directory
pnpm --filter ./apps/web build

## Get current AWS credentails associated account info
aws sts get-caller-identity

## CDK bootstrap
pnpm cdk bootstrap

## CDK diff
pnpm cdk diff

## Ruff check fix 
python -m ruff check . --fix

## PIP Install
python -m pip install -e ".[dev]"




