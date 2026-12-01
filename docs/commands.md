## Clean up local resources
Remove-Item -Recurse -Force services/generator/.local-output/images
Remove-Item -Recurse -Force apps/web/public/images

## Manualy generate new sheep 
.\services\generator\.venv\Scripts\python.exe -m sheep_generator.cli `
  --output-dir services/generator/.local-output `
  --now 2026-10-05T00:00:00+00:00

## Copy items to client public for visual reconcillation
Copy-Item -Recurse -Force services/generator/.local-output/* apps/web/public/

## Move locally generated sheep to vue public for testing
Copy-Item -Recurse -Force services/generator/.local-output/* apps/web/public/