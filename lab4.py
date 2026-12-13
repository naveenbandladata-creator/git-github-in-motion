"""Real runs for Git & GitHub in Motion, Phase 4 (episodes gh30..gh36): Git in a real data team.
Runs against the real github.com/naveenbandladata-creator/airflow-in-motion (the IPL Airflow repo from Airflow in Motion).
Run part by part: python3 lab/lab4.py <part>. Transcripts -> lab/transcripts/ghNN*.json.
Force pushes are done by Naveen on his laptop (the cloud session cannot force-push to GitHub); his outputs are pasted in.
"""
import json, os, sys, time, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab2 import Lab, ENV, HOMEDIR
from lab3 import wait_run as _wait_run
import lab3

R4 = 'repos/naveenbandladata-creator/airflow-in-motion'
URL4 = 'https://github.com/naveenbandladata-creator/airflow-in-motion.git'
REPO = '~/airflow-in-motion'

TOP = '''"""IPL top run scorers per season. Team project for Git & GitHub in Motion, Phase 4."""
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
'''
TEST = '''"""Tests for the team project dags. Run with:  pytest team-project/tests"""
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
'''


def gh4(l, args, tag=None):
    return l.run(f'gh api {R4}/{args}', tag=tag, show=tag is not None)


def wait_run(l, sha, tag, name=None):
    old = lab3.R
    lab3.R = R4
    try:
        _wait_run(l, sha, tag, name)
    finally:
        lab3.R = old


def head(l):
    return l.run('git rev-parse HEAD', show=False).strip()


def ensure_clone(l):
    if not os.path.isdir(REPO.replace('~', HOMEDIR)):
        l.run('git config --global user.name "Naveen"', show=False)
        l.run('git config --global user.email "350774076+naveenbandladata-creator@users.noreply.github.com"', show=False)
        l.run(f'git clone -q --depth 30 {URL4}', show=False)
    l.cwd = REPO.replace('~', HOMEDIR)
    l.run('git reset -q --hard && git switch -q main && git pull -q', show=False)
    assert l.run('git branch --show-current', show=False).strip() == 'main'


# ---- gh30 Branching strategies: GitHub flow for real (branch -> PR -> CI -> merge -> delete)
def part_flow():
    l = Lab('gh30')
    l.run(f'git clone -q --depth 30 {URL4}' if not os.path.isdir(REPO.replace('~', HOMEDIR)) else 'true', show=False)
    l.run('git config --global user.name "Naveen"', show=False)
    l.run('git config --global user.email "350774076+naveenbandladata-creator@users.noreply.github.com"', show=False)
    l.run('cd airflow-in-motion', tag='cd')
    l.run('git switch main && git pull', tag='pull')
    l.run('git switch -c feature/top-scorers', tag='branch')
    l.edit('team-project/dags/ipl_top_scorers.py', TOP, tag='edit_dag')
    l.run('git add team-project && git commit -m "Add top run scorers dag"', tag='c1')
    l.edit('team-project/tests/test_dags.py', TEST, tag='edit_test')
    l.run('git add team-project && git commit -m "Test the team-project dags"', tag='c2')
    l.run('git push -u origin feature/top-scorers', tag='push')
    sha = head(l)
    l.run(f'gh api {R4}/pulls -f title="Add top run scorers dag" -f head=feature/top-scorers -f base=main '
          f'-f body="New dag: top run scorers per season, with tests." --jq ".number, .html_url"', tag='pr')
    wait_run(l, sha, 'checks')
    l.save()
    return sha


def part_flow_merge(pr):
    l = Lab('gh30b')
    ensure_clone(l)
    l.run(f'gh api -X PUT {R4}/pulls/{pr}/merge -f merge_method=merge --jq .message', tag='merge')
    l.run('git switch main && git pull', tag='pull')
    l.run('git branch -d feature/top-scorers', tag='delete')
    l.run('git log --oneline --graph -5', tag='graph')
    l.save()

WK1 = TOP.replace('top run scorers', 'top wicket takers').replace('ipl_top_scorers', 'ipl_top_wickets').replace('top_scorers', 'top_wickets') \
         .replace('SELECT season, batter, SUM(runs_batter) AS runs', 'SELECT season, bowler, COUNT(*) AS wickets') \
         .replace('FROM balls GROUP BY season, batter', 'FROM balls WHERE wicket_kind IS NOT NULL\n            GROUP BY season, bowler') \
         .replace('ORDER BY season, runs DESC', 'ORDER BY season, wickets DESC')
WK0 = WK1.replace('    top_wickets()\n', '    top_wickets()   # TODO tests\n')
README_TP = '# Team project\n\nDags our team adds to the IPL platform, one pull request at a time.\n\n- ipl_top_scorers: top run scorers per season\n'
FIX = 'import pendulum'


# ---- gh31 Rewriting history safely: rebase, interactive rebase (squash), cherry-pick
def part_rebase():
    l = Lab('gh31')
    ensure_clone(l)
    l.run('git switch -c feature/wickets', tag='branch')
    l.edit('team-project/dags/ipl_top_wickets.py', WK0, tag='edit1')
    l.run('git add team-project && git commit -m "wip"', tag='c1')
    l.edit('team-project/dags/ipl_top_wickets.py', WK1, tag='edit2')
    l.run('git commit -am "wip fix"', tag='c2')
    l.edit('team-project/dags/ipl_top_wickets.py', WK1.replace('tags=["ipl", "team-project"]', 'tags=["ipl", "team-project", "wickets"]'), tag='edit3')
    l.run('git commit -am "more wip"', tag='c3')
    l.run('git log --oneline -4', tag='messy')
    l.run('git push -u origin feature/wickets', tag='push1')
    # teammate pushes to main meanwhile (a second clone = Priya's laptop)
    t = Lab('gh31t')
    t.cwd = HOMEDIR
    t.run(f'rm -rf priya && git clone -q --depth 30 {URL4} priya', show=False)
    t.cwd = HOMEDIR + '/priya'
    t.edit('team-project/README.md', README_TP, tag='t_edit')
    t.run('git add team-project/README.md && git commit -m "Explain the team project" && git push -q origin main', tag='t_push')
    t.save()
    l.run('git fetch', tag='fetch')
    l.run('git log --oneline --graph --all -6', tag='diverged')
    l.run('git rebase origin/main', tag='rebase')
    l.run('git log --oneline --graph -5', tag='linear')
    open('/tmp/seqed.sh', 'w').write('#!/bin/bash\ncp "$1" /tmp/todo_before.txt\nsed -i -e "2,3s/^pick/squash/" "$1"\ncp "$1" /tmp/todo_after.txt\n')
    open('/tmp/msged.sh', 'w').write('#!/bin/bash\nprintf "Add top wicket takers dag\\n" > "$1"\n')
    os.chmod('/tmp/seqed.sh', 0o755); os.chmod('/tmp/msged.sh', 0o755)
    l.run('GIT_SEQUENCE_EDITOR=/tmp/seqed.sh GIT_EDITOR=/tmp/msged.sh git rebase -i HEAD~3', show=False)
    before = [x for x in open('/tmp/todo_before.txt').read().splitlines() if x and not x.startswith('#')]
    after = [x for x in open('/tmp/todo_after.txt').read().splitlines() if x and not x.startswith('#')]
    l.steps.append(dict(cwd=l.show_cwd(), cmd='git rebase -i HEAD~3', out='Successfully rebased and updated refs/heads/feature/wickets.', code=0,
                        tag='squash', todo_before=before, todo_after=after))
    l.run('git log --oneline -3', tag='clean')
    l.run('git show --stat HEAD', tag='show')
    l.run('git push', tag='e_rejected')
    l.run('git push origin HEAD:feature/wickets-clean', tag='push_clean')
    l.save()


# ---- gh31 cherry-pick: one fix from main onto the release branch
def part_cherry():
    l = Lab('gh31c')
    ensure_clone(l)
    l.run('git switch -c release/team-v1 cbe6764', tag='rel')
    l.run('git push -q -u origin release/team-v1', show=False)
    l.run('git switch main', show=False)
    l.edit('team-project/dags/ipl_top_scorers.py', TOP.replace('GROUP BY season, batter', 'WHERE batter IS NOT NULL\n            GROUP BY season, batter'), tag='fix_edit')
    l.run('git commit -am "Skip balls with no batter in top scorers"', tag='fix')
    l.run('git push -q origin main', show=False)
    sha = l.run('git rev-parse --short HEAD', show=False).strip()
    l.run('git switch release/team-v1', tag='sw')
    l.run(f'git cherry-pick {sha}', tag='pick')
    l.run('git status --short', tag='st')
    l.save()

CFG_LEAK = 'S3_BUCKET = "ipl-exports"\nAWS_ACCESS_KEY_ID = "AKIAIOSFODNN7EXAMPLE"\nAWS_SECRET_ACCESS_KEY = "wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY"\n'
CFG_OK = 'import os\n\nS3_BUCKET = "ipl-exports"\n# keys come from the environment (an Airflow connection in production), never from Git\nAWS_ACCESS_KEY_ID = os.environ.get("AWS_ACCESS_KEY_ID")\nAWS_SECRET_ACCESS_KEY = os.environ.get("AWS_SECRET_ACCESS_KEY")\n'


# ---- gh32 Rescue missions: reflog after reset --hard, a deleted branch, a leaked key
def part_rescue():
    l = Lab('gh32')
    ensure_clone(l)
    l.run('git switch -c feature/sixes', tag='branch')
    for n, msg in [(1, 'Add sixes per season query'), (2, 'Add sixes dag schedule')]:
        l.edit(f'team-project/sql/sixes_{n}.sql', f'-- sixes, step {n}\nSELECT season, COUNT(*) FROM balls WHERE runs_batter = 6 GROUP BY season;\n', tag=f'e{n}')
        l.run(f'git add team-project && git commit -q -m "{msg}"', show=False)
    l.run('git log --oneline -3', tag='before')
    l.run('git reset --hard HEAD~2', tag='oops')
    l.run('git log --oneline -2', tag='gone')
    l.run('git reflog -4', tag='reflog')
    l.run('git reset --hard HEAD@{1}', tag='back')
    l.run('git log --oneline -3', tag='after')
    l.run('git switch main', tag='main')
    l.run('git branch -d feature/sixes', tag='e_not_merged')
    l.run('git branch -D feature/sixes', tag='deleted')
    l.run('git reflog -3', tag='reflog2')
    sha = l.run("git reflog --format=%h -1 'HEAD@{1}'", show=False).strip()
    l.run(f'git switch -c feature/sixes {sha}', tag='restored')
    l.run('git log --oneline -2', tag='restored_log')
    l.save()


def part_leak():
    l = Lab('gh32b')
    ensure_clone(l)
    l.run('git switch -c feature/s3-export', tag='branch')
    l.edit('team-project/config.py', CFG_LEAK, tag='leak_edit')
    l.run('git add team-project && git commit -m "Add S3 export config"', tag='leak_commit')
    l.run('git push -u origin feature/s3-export', tag='leak_push')
    l.save()


def part_leak_fix():
    l = Lab('gh32c')
    l.cwd = REPO.replace('~', HOMEDIR)
    l.run('git switch feature/s3-export', show=False)
    l.run('git log --oneline -S AKIA -- team-project', tag='find')
    l.edit('team-project/config.py', CFG_OK, tag='ok_edit')
    l.run('git commit -a --amend -m "Add S3 export config (keys from the environment)"', tag='amend')
    l.run('git log --oneline -S AKIA -- team-project', tag='find_after')
    l.run('git push', tag='e_rejected')
    l.run('git push origin HEAD:feature/s3-export-clean', tag='push_clean')
    l.save()


def make_csv(path, mb):
    row = '1473000,2026,Mumbai Indians,Chennai Super Kings,RG Sharma,DL Chahar,4,0,\n'
    with open(path, 'w') as f:
        f.write('match_id,season,batting_team,bowling_team,batter,bowler,runs_batter,extras,wicket_kind\n')
        for _ in range(mb * 1024 * 1024 // len(row)): f.write(row)


# ---- gh33 Data-repo hygiene: a file too big for GitHub, Git LFS, notebooks, .gitignore
def part_big():
    l = Lab('gh33')
    ensure_clone(l)
    l.run('git switch -c feature/ball-data', tag='branch')
    make_csv(os.path.join(l.cwd, 'team-project', 'all_balls.csv'), 120)
    l.run('ls -lh team-project/all_balls.csv', tag='ls')
    l.run('git add team-project/all_balls.csv && git commit -m "Add all IPL balls as CSV"', tag='commit')
    l.run('git push -u origin feature/ball-data', tag='e_too_big')
    l.run('git reset --soft HEAD~1', tag='undo')
    l.run('git restore --staged team-project/all_balls.csv', tag='unstage')
    l.save()

NB = lambda out: json.dumps({"cells": [{"cell_type": "code", "execution_count": 7, "id": "a1", "metadata": {}, "outputs": [{"name": "stdout", "output_type": "stream", "text": [out]}],
    "source": ["import pandas as pd\n", "balls = pd.read_csv('all_balls.csv')\n", "print(balls.runs_batter.sum(), 'runs')"]}],
    "metadata": {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}}, "nbformat": 4, "nbformat_minor": 5}, indent=1) + '\n'


def part_lfs():
    l = Lab('gh33b')
    l.cwd = REPO.replace('~', HOMEDIR)
    l.run('git switch feature/ball-data', show=False)
    l.edit('.gitignore', '# data files stay out of Git\nteam-project/*.csv\n.env\n', tag='ignore')
    l.run('git status --short', tag='status_ignored')
    l.run('git lfs install', tag='lfs_install')
    l.run('git lfs track "*.parquet"', tag='lfs_track')
    l.run('cat .gitattributes', tag='attrs')
    with open(os.path.join(l.cwd, 'team-project', 'season_2026.parquet'), 'wb') as f: f.write(os.urandom(15 * 1024 * 1024))
    l.run('ls -lh team-project/season_2026.parquet', tag='ls')
    l.run('git add .gitignore .gitattributes team-project/season_2026.parquet && git commit -m "Track parquet files with Git LFS"', tag='commit')
    l.run('git lfs ls-files', tag='lfs_ls')
    l.run('git push -u origin feature/ball-data', tag='push')
    l.run('git show HEAD:team-project/season_2026.parquet', tag='pointer')
    l.save()


def part_nb():
    l = Lab('gh33c')
    l.cwd = REPO.replace('~', HOMEDIR)
    l.run('git switch feature/ball-data', show=False)
    l.edit('.gitignore', '.env\nlogs/\nplugins/\nconfig/\n__pycache__/\n*.pyc\n\n# data files stay out of Git\nteam-project/*.csv\n', tag='ignore_full')
    l.run('git commit -q -am "Keep the existing ignore rules"', tag='ignore_commit')
    l.edit('team-project/explore.ipynb', NB('183754 runs\n'), tag='nb1')
    l.run('git add team-project/explore.ipynb && git commit -q -m "Add exploration notebook"', tag='nb_commit')
    l.edit('team-project/explore.ipynb', NB('183754 runs\n').replace('"execution_count": 7', '"execution_count": 12').replace('183754', '184002'), tag='nb2')
    l.run('git diff --stat', tag='nb_stat')
    l.run('git diff', tag='nb_diff')
    l.run('git checkout -- team-project/explore.ipynb', show=False)
    l.run('nbstripout --install', tag='strip_install')
    l.run('git rm -q --cached team-project/explore.ipynb && git add team-project/explore.ipynb && git commit -q -m "Strip notebook outputs"', tag='strip_commit')
    l.edit('team-project/explore.ipynb', NB('184002 runs\n').replace('"execution_count": 7', '"execution_count": 12'), tag='nb3')
    l.run('git status --short', tag='nb_status')
    l.run('git show HEAD:team-project/explore.ipynb | head -12', tag='nb_clean')
    l.run('git push', tag='push')
    l.save()

WF_NEW = """name: Test dags

on:
  push:
  pull_request:

jobs:
  test:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - uses: actions/setup-python@v6
        with:
          python-version: "3.12"
      - name: Install Airflow 3.4.0 and pytest
        run: |
          pip install "apache-airflow==3.4.0" apache-airflow-providers-postgres pytest \\
            --constraint https://raw.githubusercontent.com/apache/airflow/constraints-3.4.0/constraints-3.12.txt
      - name: Run the dag tests
        run: pytest video-09-alerts-checks-tests/tests team-project/tests -v

  deploy:
    needs: test
    if: github.event_name == 'push' && github.ref == 'refs/heads/main'
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - name: Package the team dags
        run: tar czf team-dags.tar.gz -C team-project dags
      - uses: actions/upload-artifact@v4
        with:
          name: team-dags
          path: team-dags.tar.gz
"""
FOURS = TOP.replace('top run scorers', 'fours').replace('ipl_top_scorers', 'ipl_fours').replace('top_scorers', 'fours') \
           .replace('SELECT season, batter, SUM(runs_batter) AS runs', 'SELECT season, COUNT(*) AS fours') \
           .replace('FROM balls GROUP BY season, batter', 'FROM balls WHERE runs_batter = 4 GROUP BY season') \
           .replace('ORDER BY season, runs DESC', 'ORDER BY season')
FOURS_BAD = FOURS.replace('from airflow.sdk import dag, task', 'from airflow.sdk import dag, taks')


# ---- gh34 CI/CD for data: the robot never tested our folder; test it, then deploy on merge
def part_ci():
    l = Lab('gh34')
    ensure_clone(l)
    l.run('git switch -c feature/fours-per-season', tag='branch')
    l.edit('team-project/dags/ipl_fours.py', FOURS_BAD, tag='bad_edit')
    l.run('git add team-project && git commit -m "Add fours per season dag"', tag='c1')
    l.run('git push -u origin feature/fours-per-season', tag='push1')
    sha = head(l)
    l.run(f'gh api {R4}/pulls -f title="Add fours per season dag" -f head=feature/fours-per-season -f base=main -f body="Fours per season." --jq ".number, .html_url"', tag='pr')
    wait_run(l, sha, 'checks1')
    l.run('git mv team-project/tests/test_dags.py team-project/tests/test_team_dags.py', tag='mv')
    l.edit('.github/workflows/test-dags.yml', WF_NEW, tag='wf_edit')
    l.run('git commit -am "Test the team-project dags in CI, deploy on merge"', tag='c2')
    l.run('git push', tag='push2')
    sha = head(l)
    wait_run(l, sha, 'checks2')
    l.save()
    return sha


def part_ci_fix():
    l = Lab('gh34b')
    l.cwd = REPO.replace('~', HOMEDIR)
    l.run('git switch feature/fours-per-season', show=False)
    l.edit('team-project/dags/ipl_fours.py', FOURS, tag='fix_edit')
    l.run('git commit -am "Fix the import in the fours dag"', tag='c3')
    l.run('git push', tag='push3')
    wait_run(l, head(l), 'checks3')
    l.save()


def part_ci_merge(pr):
    l = Lab('gh34c')
    ensure_clone(l)
    l.run(f'gh api -X PUT {R4}/pulls/{pr}/merge -f merge_method=squash --jq .message', tag='merge')
    l.run('git pull -q', show=False)
    wait_run(l, head(l), 'deploy')
    l.run('git log --oneline -3', tag='log')
    l.save()


if __name__ == '__main__':
    p = sys.argv[1]
    if p == 'flow': part_flow()
    elif p == 'flow_merge': part_flow_merge(sys.argv[2])
    elif p == 'ci_merge': part_ci_merge(sys.argv[2])
    else: globals()['part_' + p]()
