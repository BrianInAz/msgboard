# Branch promotion and synchronization

`develop` is the integration and default branch. `main` is the production
branch. Feature and fix branches target `develop`; promotions target `main`
from `develop` (or an authorized `hotfix/` branch). Required reviews and checks
apply to both branches.

`main` requires linear history, so a promotion is normally squash-merged. A
squash creates a new commit on `main` that is not an ancestor of `develop`,
even when their files are identical. Without a back-merge, later promotion PRs
can repeat already-promoted changes and fail the up-to-date check.

After a squash promotion, synchronize `main` back into `develop`:

1. Fetch the current branches and create a `chore/` topic branch from the
   current `develop`.
2. Merge the current `main` into that topic branch with `git merge --no-ff`.
   Resolve any conflicts and validate the result. The merge must retain `main`
   as a parent; copying its files or squash-merging it does not synchronize
   history.
3. Open a PR from the topic branch into `develop`. Complete the required
   reviews and checks, then merge that PR using a **merge commit**, not squash
   or rebase. This preserves the `main` ancestry in `develop`.
4. Fetch the merged branches and verify `git merge-base --is-ancestor
   origin/main origin/develop` succeeds. Review `git diff --stat
   origin/main...origin/develop`; it should contain only changes made since
   the promotion. A synchronization PR can have no file changes and still be
   needed to join the histories.

Use the same back-merge after a `hotfix/` is promoted to `main`. Do not bypass
failed checks, force-push, or update a protected branch directly.
