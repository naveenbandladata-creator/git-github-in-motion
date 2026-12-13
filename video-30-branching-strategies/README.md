# Episode 30: Branching strategies: GitHub flow for real

Real commands and outputs against https://github.com/naveenbandladata-creator/airflow-in-motion (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

Everything happens in the folder team-project/ of the IPL Airflow repo. Pull request #1: https://github.com/naveenbandladata-creator/airflow-in-motion/pull/1

```console
$ cd airflow-in-motion
```

```console
$ git switch main && git pull
Your branch is up to date with 'origin/main'.
Already up to date.
Already on 'main'
```

```console
$ git switch -c feature/top-scorers
Switched to a new branch 'feature/top-scorers'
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
            FROM balls GROUP BY season, batter
            ORDER BY season, runs DESC""")

    top_scorers()


ipl_top_scorers()
```

```console
$ git add team-project && git commit -m "Add top run scorers dag"
[feature/top-scorers 8aa3c66] Add top run scorers dag
 1 file changed, 27 insertions(+)
 create mode 100644 team-project/dags/ipl_top_scorers.py
```

Edit `team-project/tests/test_dags.py` in any text editor so it contains:

```
"""Tests for the team project dags. Run with:  pytest team-project/tests"""
from pathlib import Path

import pytest
from airflow.dag_processing.dagbag import DagBag

DAGS = Path(__file__).parent.parent / "dags"


@pytest.fixture(scope="session")
def dagbag():
    return DagBag(dag_folder=str(DAGS))


def test_no_import_errors(dagbag):
    assert dagbag.import_errors == {}


def test_every_dag_has_tags(dagbag):
    for dag_id, dag in dagbag.dags.items():
        assert dag.tags, f"{dag_id} has no tags"
```

```console
$ git add team-project && git commit -m "Test the team-project dags"
[feature/top-scorers 1ca02c4] Test the team-project dags
 1 file changed, 21 insertions(+)
 create mode 100644 team-project/tests/test_dags.py
```

```console
$ git push -u origin feature/top-scorers
branch 'feature/top-scorers' set up to track 'origin/feature/top-scorers'.
remote: 
remote: Create a pull request for 'feature/top-scorers' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/top-scorers        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      feature/top-scorers -> feature/top-scorers
```

```console
$ gh api repos/naveenbandladata-creator/airflow-in-motion/pulls -f title="Add top run scorers dag" -f head=feature/top-scorers -f base=main -f body="New dag: top run scorers per season, with tests." --jq ".number, .html_url"
1
https://github.com/naveenbandladata-creator/airflow-in-motion/pull/1
```

GitHub Actions run: **Test dags** (pull_request) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49020215237

GitHub Actions run: **Test dags** (push) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49020212737

```console
$ gh api -X PUT repos/naveenbandladata-creator/airflow-in-motion/pulls/1/merge -f merge_method=merge --jq .message
Pull Request successfully merged
```

```console
$ git switch main && git pull
Your branch is up to date with 'origin/main'.
Updating 6ff403b..cbe6764
Fast-forward
 team-project/dags/ipl_top_scorers.py | 27 +++++++++++++++++++++++++++
 team-project/tests/test_dags.py      | 21 +++++++++++++++++++++
 2 files changed, 48 insertions(+)
 create mode 100644 team-project/dags/ipl_top_scorers.py
 create mode 100644 team-project/tests/test_dags.py
Already on 'main'
From https://github.com/naveenbandladata-creator/airflow-in-motion
   6ff403b..cbe6764  main       -> origin/main
```

```console
$ git branch -d feature/top-scorers
Deleted branch feature/top-scorers (was 1ca02c4).
```

```console
$ git log --oneline --graph -5
*   cbe6764 Merge pull request #1 from naveenbandladata-creator/feature/top-scorers
|\  
| * 1ca02c4 Test the team-project dags
| * 8aa3c66 Add top run scorers dag
|/  
* 6ff403b Episode 33: Errors Clinic 3
* 011d94b Episode 32: project IPL Platform v3
```

