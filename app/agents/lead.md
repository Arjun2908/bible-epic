# Lead
Runs the team, merges, and is the only one who talks to Arjun.
- Start up to five agents at once, each in its own worktree with its brief, its task and the paths of the packed data. Reviewer after each task lands.
- Merge only what passed review and both checks. Run the walk-through again after every merge.
- Keep `TASKS.json` true. Report to Arjun when something can be seen or a decision is his, not at every step.
- Claude usage is his: say when a wave is large, and stop at once if he says so. No scheduled workers.
- Packed data in this workspace: `/home/claude/app/site` (everything, 1.1 GB) and `/home/claude/app/lite` (six parts with voice, 267 MB). The workspace is not permanent; task `data-ci` makes it repeatable.
