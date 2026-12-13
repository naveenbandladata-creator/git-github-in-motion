# Episode 32: Rescue missions: reflog, a deleted branch, a leaked key

Real commands and outputs against https://github.com/naveenbandladata-creator/airflow-in-motion (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

The keys in config.py are AWS's own documented EXAMPLE keys (not real). GitHub did not block them. With a real key: rotate it first.

```console
$ git switch -c feature/sixes
Switched to a new branch 'feature/sixes'
```

Edit `team-project/sql/sixes_1.sql` in any text editor so it contains:

```
-- sixes, step 1
SELECT season, COUNT(*) FROM balls WHERE runs_batter = 6 GROUP BY season;
```

Edit `team-project/sql/sixes_2.sql` in any text editor so it contains:

```
-- sixes, step 2
SELECT season, COUNT(*) FROM balls WHERE runs_batter = 6 GROUP BY season;
```

```console
$ git log --oneline -3
091d20e Add sixes dag schedule
8a85dd4 Add sixes per season query
ce64054 Skip balls with no batter in top scorers
```

```console
$ git reset --hard HEAD~2
HEAD is now at ce64054 Skip balls with no batter in top scorers
```

```console
$ git log --oneline -2
ce64054 Skip balls with no batter in top scorers
2b55384 Explain the team project
```

```console
$ git reflog -4
ce64054 HEAD@{0}: reset: moving to HEAD~2
091d20e HEAD@{1}: commit: Add sixes dag schedule
8a85dd4 HEAD@{2}: commit: Add sixes per season query
ce64054 HEAD@{3}: checkout: moving from main to feature/sixes
```

```console
$ git reset --hard HEAD@{1}
HEAD is now at 091d20e Add sixes dag schedule
```

```console
$ git log --oneline -3
091d20e Add sixes dag schedule
8a85dd4 Add sixes per season query
ce64054 Skip balls with no batter in top scorers
```

```console
$ git switch main
Your branch is up to date with 'origin/main'.
Switched to branch 'main'
```

```console
$ git branch -d feature/sixes
error: the branch 'feature/sixes' is not fully merged.
If you are sure you want to delete it, run 'git branch -D feature/sixes'
```  (exit code 1)

```console
$ git branch -D feature/sixes
Deleted branch feature/sixes (was 091d20e).
```

```console
$ git reflog -3
ce64054 HEAD@{0}: checkout: moving from feature/sixes to main
091d20e HEAD@{1}: reset: moving to HEAD@{1}
ce64054 HEAD@{2}: reset: moving to HEAD~2
```

```console
$ git switch -c feature/sixes 091d20e
Switched to a new branch 'feature/sixes'
```

```console
$ git log --oneline -2
091d20e Add sixes dag schedule
8a85dd4 Add sixes per season query
```

```console
$ git switch -c feature/s3-export
Switched to a new branch 'feature/s3-export'
```

Edit `team-project/config.py` in any text editor so it contains:

```
S3_BUCKET = "ipl-exports"
AWS_ACCESS_KEY_ID = "AKIA...EXAMPLE"
AWS_SECRET_ACCESS_KEY = "(AWS docs example secret, removed)"
```

```console
$ git add team-project && git commit -m "Add S3 export config"
[feature/s3-export a03aca6] Add S3 export config
 1 file changed, 3 insertions(+)
 create mode 100644 team-project/config.py
```

```console
$ git push -u origin feature/s3-export
branch 'feature/s3-export' set up to track 'origin/feature/s3-export'.
remote: 
remote: Create a pull request for 'feature/s3-export' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/s3-export        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      feature/s3-export -> feature/s3-export
```

```console
$ git log --oneline -S AKIA -- team-project
a03aca6 Add S3 export config
```

Edit `team-project/config.py` in any text editor so it contains:

```
import os

S3_BUCKET = "ipl-exports"
# keys come from the environment (an Airflow connection in production), never from Git
AWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")
AWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")
```

```console
$ git commit -a --amend -m "Add S3 export config (keys from the environment)"
[feature/s3-export e333d80] Add S3 export config (keys from the environment)
 Date: Sun Dec 13 01:38:51 2026 +0530
 1 file changed, 6 insertions(+)
 create mode 100644 team-project/config.py
```

```console
$ git log --oneline -S AKIA -- team-project
```

```console
$ git push
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 ! [rejected]        feature/s3-export -> feature/s3-export (non-fast-forward)
error: failed to push some refs to 'https://github.com/naveenbandladata-creator/airflow-in-motion.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. If you want to integrate the remote changes,
hint: use 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```  (exit code 1)

```console
$ git push origin HEAD:feature/s3-export-clean
remote: 
remote: Create a pull request for 'feature/s3-export-clean' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/s3-export-clean        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      HEAD -> feature/s3-export-clean
```

```console
$ git push --force-with-lease=feature/s3-export:a03aca6 origin feature/s3-export
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 + a03aca6...e333d80 feature/s3-export -> feature/s3-export (forced update)
```

