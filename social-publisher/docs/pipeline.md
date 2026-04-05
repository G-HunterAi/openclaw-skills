# Dr. Nora Pipeline

1. Import source content:
   ```bash
   scripts/import-genviral.sh --file ./genviral-posts.json
   ```
2. Confirm queue:
   ```bash
   scripts/publisher.sh queue list
   ```
3. Render production slideshow:
   ```bash
   scripts/publisher.sh render slideshow --id <id>
   ```
4. Render preview with watermark:
   ```bash
   scripts/publisher.sh render preview --id <id>
   ```
5. Review media in `workspace/previews/`.
6. Schedule or send:
   ```bash
   scripts/publisher.sh post schedule --id <id> --at "2026-03-01 09:00"
   scripts/publisher.sh post send --id <id>
   ```
7. Track outcomes:
   ```bash
   scripts/publisher.sh analytics summary
   scripts/publisher.sh analytics top
   ```
