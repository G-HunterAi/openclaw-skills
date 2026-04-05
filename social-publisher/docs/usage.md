# Usage

All commands are run from `skills/social-publisher`.

```bash
scripts/publisher.sh queue list
scripts/publisher.sh queue add --file ./my-posts.json
scripts/publisher.sh queue next
scripts/publisher.sh post send --id <id>
scripts/publisher.sh post schedule --id <id> --at "YYYY-MM-DD HH:MM"
scripts/publisher.sh post status --id <id>
scripts/publisher.sh render slideshow --id <id>
scripts/publisher.sh render preview --id <id>
scripts/publisher.sh template list
scripts/publisher.sh template save --name <name>
scripts/publisher.sh analytics summary
scripts/publisher.sh analytics top
scripts/publisher.sh kill
```

Use `--yes` on destructive commands to skip confirmation.
