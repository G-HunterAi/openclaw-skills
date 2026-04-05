# social-publisher

In-house social publishing pipeline replacing Genviral.

## Dr. Nora day-1 workflow

1. Setup env vars from `docs/setup.md`.
2. Import legacy posts:
   ```bash
   scripts/import-genviral.sh --file ./genviral-posts.json
   ```
3. Choose next post:
   ```bash
   scripts/publisher.sh queue next
   ```
4. Render output + preview:
   ```bash
   scripts/publisher.sh render slideshow --id <id>
   scripts/publisher.sh render preview --id <id>
   ```
5. Send now or schedule:
   ```bash
   scripts/publisher.sh post send --id <id>
   scripts/publisher.sh post schedule --id <id> --at "YYYY-MM-DD HH:MM"
   ```
