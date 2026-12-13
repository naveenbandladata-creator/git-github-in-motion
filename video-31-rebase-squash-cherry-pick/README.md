# Episode 31: Rewriting history safely: rebase, squash, cherry-pick

Real commands and outputs against https://github.com/naveenbandladata-creator/airflow-in-motion (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

gh31t is the teammate clone ("Priya") that pushed to main while our branch was open.

```console
$ git switch -c feature/wickets
Switched to a new branch 'feature/wickets'
```

Edit `team-project/dags/ipl_top_wickets.py` in any text editor so it contains:

```
"""IPL top wicket takers per season. Team project for Git & GitHub in Motion, Phase 4."""
import pendulum
from airflow.sdk import dag, task

CONN = "ipl_postgres"


@dag(
    schedule="0 8 * * *",                      # 08:00 India time, after ipl_load
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
    tags=["ipl", "team-project"],
)
def ipl_top_wickets():

    @task
    def top_wickets():
        from airflow.providers.postgres.hooks.postgres import PostgresHook
        return PostgresHook(postgres_conn_id=CONN).get_records("""
            SELECT season, bowler, COUNT(*) AS wickets
            FROM balls WHERE wicket_kind IS NOT NULL
            GROUP BY season, bowler
            ORDER BY season, wickets DESC""")

    top_wickets()   # TODO tests


ipl_top_wickets()
```

```console
$ git add team-project && git commit -m "wip"
[feature/wickets 2145a7e] wip
 1 file changed, 28 insertions(+)
 create mode 100644 team-project/dags/ipl_top_wickets.py
```

Edit `team-project/dags/ipl_top_wickets.py` in any text editor so it contains:

```
"""IPL top wicket takers per season. Team project for Git & GitHub in Motion, Phase 4."""
import pendulum
from airflow.sdk import dag, task

CONN = "ipl_postgres"


@dag(
    schedule="0 8 * * *",                      # 08:00 India time, after ipl_load
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
    tags=["ipl", "team-project"],
)
def ipl_top_wickets():

    @task
    def top_wickets():
        from airflow.providers.postgres.hooks.postgres import PostgresHook
        return PostgresHook(postgres_conn_id=CONN).get_records("""
            SELECT season, bowler, COUNT(*) AS wickets
            FROM balls WHERE wicket_kind IS NOT NULL
            GROUP BY season, bowler
            ORDER BY season, wickets DESC""")

    top_wickets()


ipl_top_wickets()
```

```console
$ git commit -am "wip fix"
[feature/wickets 28387e9] wip fix
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Edit `team-project/dags/ipl_top_wickets.py` in any text editor so it contains:

```
"""IPL top wicket takers per season. Team project for Git & GitHub in Motion, Phase 4."""
import pendulum
from airflow.sdk import dag, task

CONN = "ipl_postgres"


@dag(
    schedule="0 8 * * *",                      # 08:00 India time, after ipl_load
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
    tags=["ipl", "team-project", "wickets"],
)
def ipl_top_wickets():

    @task
    def top_wickets():
        from airflow.providers.postgres.hooks.postgres import PostgresHook
        return PostgresHook(postgres_conn_id=CONN).get_records("""
            SELECT season, bowler, COUNT(*) AS wickets
            FROM balls WHERE wicket_kind IS NOT NULL
            GROUP BY season, bowler
            ORDER BY season, wickets DESC""")

    top_wickets()


ipl_top_wickets()
```

```console
$ git commit -am "more wip"
[feature/wickets 887401d] more wip
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ git log --oneline -4
887401d more wip
28387e9 wip fix
2145a7e wip
cbe6764 Merge pull request #1 from naveenbandladata-creator/feature/top-scorers
```

```console
$ git push -u origin feature/wickets
branch 'feature/wickets' set up to track 'origin/feature/wickets'.
remote: 
remote: Create a pull request for 'feature/wickets' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/wickets        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      feature/wickets -> feature/wickets
```

```console
$ git fetch
From https://github.com/naveenbandladata-creator/airflow-in-motion
 * branch            feature/wickets -> FETCH_HEAD
   cbe6764..2b55384  main       -> origin/main
```

```console
$ git log --oneline --graph --all -6
* 2b55384 Explain the team project
| * 887401d more wip
| * 28387e9 wip fix
| * 2145a7e wip
|/  
*   cbe6764 Merge pull request #1 from naveenbandladata-creator/feature/top-scorers
|\  
| * 1ca02c4 Test the team-project dags
```

```console
$ git rebase origin/main
Rebasing (1/3)
Rebasing (2/3)
Rebasing (3/3)

                                                                                
Successfully rebased and updated refs/heads/feature/wickets.
```

```console
$ git log --oneline --graph -5
* 6883e2a more wip
* 9ddfe13 wip fix
* 19595e8 wip
* 2b55384 Explain the team project
*   cbe6764 Merge pull request #1 from naveenbandladata-creator/feature/top-scorers
|\  
```

Rebase to-do list before:

```
pick 19595e8 wip
pick 9ddfe13 wip fix
pick 6883e2a more wip
```

after:

```
pick 19595e8 wip
squash 9ddfe13 wip fix
squash 6883e2a more wip
```

```console
$ git rebase -i HEAD~3
Successfully rebased and updated refs/heads/feature/wickets.
```

```console
$ git log --oneline -3
2a39220 Add top wicket takers dag
2b55384 Explain the team project
cbe6764 Merge pull request #1 from naveenbandladata-creator/feature/top-scorers
```

```console
$ git show --stat HEAD
commit 2a39220645de19d543dbdb76b4a9c5d368ca1245
Author: Naveen <350774076+naveenbandladata-creator@users.noreply.github.com>
Date:   Sun Dec 13 01:38:14 2026 +0530

    Add top wicket takers dag

 team-project/dags/ipl_top_wickets.py | 28 ++++++++++++++++++++++++++++
 1 file changed, 28 insertions(+)
```

```console
$ git push
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 ! [rejected]        feature/wickets -> feature/wickets (non-fast-forward)
error: failed to push some refs to 'https://github.com/naveenbandladata-creator/airflow-in-motion.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. If you want to integrate the remote changes,
hint: use 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```  (exit code 1)

```console
$ git push origin HEAD:feature/wickets-clean
remote: 
remote: Create a pull request for 'feature/wickets-clean' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/wickets-clean        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      HEAD -> feature/wickets-clean
```

Edit `team-project/README.md` in any text editor so it contains:

```
# Team project

Dags our team adds to the IPL platform, one pull request at a time.

- ipl_top_scorers: top run scorers per season
```

```console
$ git add team-project/README.md && git commit -m "Explain the team project" && git push -q origin main
[main 2b55384] Explain the team project
 1 file changed, 5 insertions(+)
 create mode 100644 team-project/README.md
```

```console
$ git push --force-with-lease=feature/wickets:887401d origin feature/wickets
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 + 887401d...2a39220 feature/wickets -> feature/wickets (forced update)
```

```console
$ git switch -c release/team-v1 cbe6764
Switched to a new branch 'release/team-v1'
```

Edit `team-project/dags/ipl_top_scorers.py` in any text editor so it contains:

```
"""IPL top run scorers per season. Team project for Git & GitHub in Motion, Phase 4."""
import pendulum
from airflow.sdk import dag, task

CONN = "ipl_postgres"


@dag(
    schedule="0 8 * * *",                      # 08:00 India time, after ipl_load
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
    tags=["ipl", "team-project"],
)
def ipl_top_scorers():

    @task
    def top_scorers():
        from airflow.providers.postgres.hooks.postgres import PostgresHook
        return PostgresHook(postgres_conn_id=CONN).get_records("""
            SELECT season, batter, SUM(runs_batter) AS runs
            FROM balls WHERE batter IS NOT NULL
            GROUP BY season, batter
            ORDER BY season, runs DESC""")

    top_scorers()


ipl_top_scorers()
```

```console
$ git commit -am "Skip balls with no batter in top scorers"
[main ce64054] Skip balls with no batter in top scorers
 1 file changed, 2 insertions(+), 1 deletion(-)
```

```console
$ git switch release/team-v1
Switched to branch 'release/team-v1'
```

```console
$ git cherry-pick ce64054
[release/team-v1 8d32849] Skip balls with no batter in top scorers
 Date: Sun Dec 13 01:38:27 2026 +0530
 1 file changed, 2 insertions(+), 1 deletion(-)
```

```console
$ git status --short
```

```console
$ git log --oneline -3
8d32849 Skip balls with no batter in top scorers
cbe6764 Merge pull request #1 from naveenbandladata-creator/feature/top-scorers
1ca02c4 Test the team-project dags
```

```console
$ git push
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
   cbe6764..8d32849  release/team-v1 -> release/team-v1
```

