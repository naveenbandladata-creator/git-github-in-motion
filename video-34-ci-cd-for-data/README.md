# Episode 34: CI/CD for data: test every dag, deploy on merge

Real commands and outputs against https://github.com/naveenbandladata-creator/airflow-in-motion (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

Pull request #3: https://github.com/naveenbandladata-creator/airflow-in-motion/pull/3 . The final workflow is .github/workflows/test-dags.yml in the repo.

```console
$ git switch -c feature/fours-per-season
Switched to a new branch 'feature/fours-per-season'
```

Edit `team-project/dags/ipl_fours.py` in any text editor so it contains:

```
"""IPL fours per season. Team project for Git & GitHub in Motion, Phase 4."""
import pendulum
from airflow.sdk import dag, taks

CONN = "ipl_postgres"


@dag(
    schedule="0 8 * * *",                      # 08:00 India time, after ipl_load
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
    tags=["ipl", "team-project"],
)
def ipl_fours():

    @task
    def fours():
        from airflow.providers.postgres.hooks.postgres import PostgresHook
        return PostgresHook(postgres_conn_id=CONN).get_records("""
            SELECT season, COUNT(*) AS fours
            FROM balls WHERE runs_batter = 4 GROUP BY season
            ORDER BY season""")

    fours()


ipl_fours()
```

```console
$ git add team-project && git commit -m "Add fours per season dag"
[feature/fours-per-season 3a79ce4] Add fours per season dag
 1 file changed, 27 insertions(+)
 create mode 100644 team-project/dags/ipl_fours.py
```

```console
$ git push -u origin feature/fours-per-season
branch 'feature/fours-per-season' set up to track 'origin/feature/fours-per-season'.
remote: 
remote: Create a pull request for 'feature/fours-per-season' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/fours-per-season        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      feature/fours-per-season -> feature/fours-per-season
```

```console
$ gh api repos/naveenbandladata-creator/airflow-in-motion/pulls -f title="Add fours per season dag" -f head=feature/fours-per-season -f base=main -f body="Fours per season." --jq ".number, .html_url"
3
https://github.com/naveenbandladata-creator/airflow-in-motion/pull/3
```

GitHub Actions run: **Test dags** (pull_request) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49021852091

GitHub Actions run: **Test dags** (push) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49021849336

```console
$ git mv team-project/tests/test_dags.py team-project/tests/test_team_dags.py
```

Edit `.github/workflows/test-dags.yml` in any text editor so it contains:

```
name: Test dags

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
          pip install "apache-airflow==3.4.0" apache-airflow-providers-postgres pytest \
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
```

```console
$ git commit -am "Test the team-project dags in CI, deploy on merge"
[feature/fours-per-season 76db68b] Test the team-project dags in CI, deploy on merge
 2 files changed, 14 insertions(+), 1 deletion(-)
 rename team-project/tests/{test_dags.py => test_team_dags.py} (100%)
```

```console
$ git push
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
   3a79ce4..76db68b  feature/fours-per-season -> feature/fours-per-season
```

GitHub Actions run: **Test dags** (pull_request) -> failure  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49021931133

GitHub Actions run: **Test dags** (push) -> failure  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49021926669

Edit `team-project/dags/ipl_fours.py` in any text editor so it contains:

```
"""IPL fours per season. Team project for Git & GitHub in Motion, Phase 4."""
import pendulum
from airflow.sdk import dag, task

CONN = "ipl_postgres"


@dag(
    schedule="0 8 * * *",                      # 08:00 India time, after ipl_load
    start_date=pendulum.datetime(2026, 12, 1, tz="Asia/Kolkata"),
    catchup=False,
    tags=["ipl", "team-project"],
)
def ipl_fours():

    @task
    def fours():
        from airflow.providers.postgres.hooks.postgres import PostgresHook
        return PostgresHook(postgres_conn_id=CONN).get_records("""
            SELECT season, COUNT(*) AS fours
            FROM balls WHERE runs_batter = 4 GROUP BY season
            ORDER BY season""")

    fours()


ipl_fours()
```

```console
$ git commit -am "Fix the import in the fours dag"
[feature/fours-per-season 08b7636] Fix the import in the fours dag
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ git push
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
   76db68b..08b7636  feature/fours-per-season -> feature/fours-per-season
```

GitHub Actions run: **Test dags** (pull_request) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49022308624

GitHub Actions run: **Test dags** (push) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49022304045

```console
$ gh api -X PUT repos/naveenbandladata-creator/airflow-in-motion/pulls/3/merge -f merge_method=squash --jq .message
Pull Request successfully merged
```

GitHub Actions run: **Test dags** (push) -> success  https://github.com/naveenbandladata-creator/airflow-in-motion/actions/runs/49022396578

```console
$ git log --oneline -3
c0c2b92 Add fours per season dag (#3)
ce64054 Skip balls with no batter in top scorers
2b55384 Explain the team project
```


Real Actions log (`gh34_fail.log`, timestamps removed):

```text
Current runner version: '2.338.2'
##[group]Runner Image Provisioner
Hosted Compute Agent
Version: 20261111.635
Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Build Date: 2026-11-11T01:49:01Z
Worker ID: {7f6053f8-5370-4317-8c34-e8c6c5469dcb}
Region: centralus
Cloud: Azure
##[endgroup]
##[group]Operating System
Ubuntu
26.04.1
LTS
##[endgroup]
##[group]Runner Image
Image: ubuntu-26.04
Version: 20261129.15.1
Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
##[endgroup]
##[group]GITHUB_TOKEN Permissions
Contents: read
Metadata: read
Packages: read
##[endgroup]
Secret source: Actions
Cache mode: write
Prepare workflow directory
Prepare all required actions
Getting action download info
Download action repository 'actions/checkout@v5' (SHA:fbc6f3992d24b796d5a048ff273f7fcc4a7b6c09)
Download action repository 'actions/setup-python@v6' (SHA:ece7cb06caefa5fff74198d8649806c4678c61a1)
Complete job name: test
##[group]Run actions/checkout@v5
with:
  repository: naveenbandladata-creator/airflow-in-motion
  token: ***
  ssh-strict: true
  ssh-user: git
  persist-credentials: true
  clean: true
  sparse-checkout-cone-mode: true
  fetch-depth: 1
  fetch-tags: false
  show-progress: true
  lfs: false
  submodules: false
  set-safe-directory: true
  allow-unsafe-pr-checkout: false
##[endgroup]
Syncing repository: naveenbandladata-creator/airflow-in-motion
##[group]Getting Git version info
Working directory is '/home/runner/work/airflow-in-motion/airflow-in-motion'
[command]/usr/bin/git version
git version 2.56.1
##[endgroup]
Temporarily overriding HOME='/home/runner/work/_temp/b8550d47-16fb-472b-b333-7285813659cf' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]/usr/bin/git config --global --add safe.directory /home/runner/work/airflow-in-motion/airflow-in-motion
Deleting the contents of '/home/runner/work/airflow-in-motion/airflow-in-motion'
##[group]Initializing the repository
[command]/usr/bin/git init /home/runner/work/airflow-in-motion/airflow-in-motion
hint: Using 'master' as the name for the initial branch. This default branch name
hint: will change to "main" in Git 3.0. To configure the initial branch name
hint: to use in all of your new repositories, which will suppress this warning,
hint: call:
hint:
hint: 	git config --global init.defaultBranch <name>
hint:
hint: Names commonly chosen instead of 'master' are 'main', 'trunk' and
hint: 'development'. The just-created branch can be renamed via this command:
hint:
hint: 	git branch -m <name>
hint:
hint: Disable this message with "git config set advice.defaultBranchName false"
Initialized empty Git repository in /home/runner/work/airflow-in-motion/airflow-in-motion/.git/
[command]/usr/bin/git remote add origin https://github.com/naveenbandladata-creator/airflow-in-motion
##[endgroup]
##[group]Disabling automatic garbage collection
[command]/usr/bin/git config --local gc.auto 0
##[endgroup]
##[group]Setting up auth
[command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
[command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
[command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
[command]/usr/bin/git config --local http.https://github.com/.extraheader AUTHORIZATION: basic ***
##[endgroup]
##[group]Fetching the repository
[command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +b30dce57a16946dd1d79cb657b4a20f9cdf777ad:refs/remotes/pull/3/merge
From https://github.com/naveenbandladata-creator/airflow-in-motion
 * [new ref]         b30dce57a16946dd1d79cb657b4a20f9cdf777ad -> pull/3/merge
##[endgroup]
##[group]Determining the checkout info
##[endgroup]
[command]/usr/bin/git sparse-checkout disable
[command]/usr/bin/git config --local --unset-all extensions.worktreeConfig
##[group]Checking out the ref
[command]/usr/bin/git checkout --progress --force refs/remotes/pull/3/merge
Note: switching to 'refs/remotes/pull/3/merge'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

Or undo this operation with:

  git switch -

Turn off this advice by setting config variable advice.detachedHead to false

HEAD is now at b30dce5 Merge 76db68b44c967ea903b0159430f1ec708264712c into ce64054995e881c7eff8d12e4cd8f9e5ea2e6927
##[endgroup]
[command]/usr/bin/git log -1 --format=%H
b30dce57a16946dd1d79cb657b4a20f9cdf777ad
##[group]Run actions/setup-python@v6
with:
  python-version: 3.12
  check-latest: false
  token: ***
  update-environment: true
  allow-prereleases: false
  freethreaded: false
##[endgroup]
##[group]Installed versions
Successfully set up CPython (3.12.16)
##[endgroup]
##[group]Run pip install "apache-airflow==3.4.0" apache-airflow-providers-postgres pytest \
pip install "apache-airflow==3.4.0" apache-airflow-providers-postgres pytest \
  --constraint https://raw.githubusercontent.com/apache/airflow/constraints-3.4.0/constraints-3.12.txt
shell: /usr/bin/bash -e {0}
env:
  pythonLocation: /opt/hostedtoolcache/Python/3.12.16/x64
  PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.12.16/x64/lib/pkgconfig
  Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.12.16/x64
  Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.12.16/x64
  Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.12.16/x64
  LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.12.16/x64/lib
##[endgroup]
Collecting apache-airflow==3.4.0
  Downloading apache_airflow-3.4.0-py3-none-any.whl.metadata (38 kB)
Collecting apache-airflow-providers-postgres
  Downloading apache_airflow_providers_postgres-7.1.1-py3-none-any.whl.metadata (8.7 kB)
Collecting pytest
  Downloading pytest-9.2.0-py3-none-any.whl.metadata (7.9 kB)
Collecting apache-airflow-core==3.4.0 (from apache-airflow==3.4.0)
  Downloading apache_airflow_core-3.4.0-py3-none-any.whl.metadata (6.7 kB)
Collecting apache-airflow-task-sdk==1.4.0 (from apache-airflow==3.4.0)
  Downloading apache_airflow_task_sdk-1.4.0-py3-none-any.whl.metadata (5.1 kB)
Collecting a2wsgi>=1.10.8 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading a2wsgi-1.10.10-py3-none-any.whl.metadata (4.0 kB)
Collecting aiosqlite!=0.22.0,>=0.20.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading aiosqlite-0.22.1-py3-none-any.whl.metadata (4.3 kB)
Collecting alembic<2.0,>=1.13.1 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading alembic-1.20.1-py3-none-any.whl.metadata (7.3 kB)
Collecting apache-airflow-providers-common-compat>=1.7.4 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading apache_airflow_providers_common_compat-1.23.0-py3-none-any.whl.metadata (6.0 kB)
Collecting apache-airflow-providers-common-io>=1.6.3 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading apache_airflow_providers_common_io-1.11.0-py3-none-any.whl.metadata (5.7 kB)
Collecting apache-airflow-providers-common-sql>=1.28.1 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading apache_airflow_providers_common_sql-2.4.0-py3-none-any.whl.metadata (8.0 kB)
Collecting apache-airflow-providers-smtp>=3.2.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading apache_airflow_providers_smtp-3.2.0-py3-none-any.whl.metadata (4.2 kB)
Collecting apache-airflow-providers-standard>=1.9.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading apache_airflow_providers_standard-1.21.0-py3-none-any.whl.metadata (5.6 kB)
Collecting argcomplete>=1.10 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading argcomplete-3.7.2-py3-none-any.whl.metadata (16 kB)
Collecting asgiref>=2.3.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading asgiref-3.13.0-py3-none-any.whl.metadata (12 kB)
Collecting attrs!=25.2.0,>=22.1.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading attrs-26.1.0-py3-none-any.whl.metadata (8.8 kB)
Collecting cachetools>=6.0.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading cachetools-7.2.8-py3-none-any.whl.metadata (5.5 kB)
Collecting cadwyn>=8.1.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading cadwyn-8.2.0-py3-none-any.whl.metadata (4.5 kB)
Collecting colorlog>=6.8.2 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading colorlog-6.12.0-py3-none-any.whl.metadata (11 kB)
Collecting cron-descriptor>=1.2.24 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading cron_descriptor-2.2.1-py3-none-any.whl.metadata (8.2 kB)
Collecting croniter>=6.2.2 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading croniter-6.2.4-py3-none-any.whl.metadata (23 kB)
Collecting cryptography>=44.0.3 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading cryptography-50.0.2-cp311-abi3-manylinux_2_34_x86_64.whl.metadata (4.4 kB)
Collecting deprecated>=1.2.13 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading deprecated-3.0.1-py3-none-any.whl.metadata (6.5 kB)
Collecting dill>=0.2.2 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading dill-0.4.1-py3-none-any.whl.metadata (10 kB)
Collecting fastapi>=0.142.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading fastapi-0.162.0-py3-none-any.whl.metadata (26 kB)
Collecting httpx2>=2.0.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading httpx2-2.16.0-py3-none-any.whl.metadata (10 kB)
Collecting importlib-metadata>=7.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading importlib_metadata-8.9.0-py3-none-any.whl.metadata (4.5 kB)
Collecting isoduration>=20.11.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading isoduration-20.11.0-py3-none-any.whl.metadata (5.7 kB)
Collecting itsdangerous>=2.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading itsdangerous-2.2.0-py3-none-any.whl.metadata (1.9 kB)
Collecting jinja2>=3.1.5 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading jinja2-3.1.6-py3-none-any.whl.metadata (2.9 kB)
Collecting jsonschema>=4.19.1 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading jsonschema-4.26.0-py3-none-any.whl.metadata (7.6 kB)
Collecting lazy-object-proxy>=1.2.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading lazy_object_proxy-1.13.0-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (5.1 kB)
Collecting libcst>=1.8.2 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading libcst-1.9.0-cp312-cp312-manylinux_2_28_x86_64.whl.metadata (15 kB)
Collecting linkify-it-py>=2.0.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading linkify_it_py-2.2.0-py3-none-any.whl.metadata (8.6 kB)
Collecting lockfile>=0.12.2 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading lockfile-0.12.2-py2.py3-none-any.whl.metadata (2.4 kB)
Collecting methodtools>=0.4.7 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading methodtools-0.4.7-py2.py3-none-any.whl.metadata (3.0 kB)
Collecting msgspec>=0.19.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading msgspec-0.22.0-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (6.0 kB)
Collecting natsort>=8.4.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading natsort-8.4.0-py3-none-any.whl.metadata (21 kB)
Collecting opentelemetry-api>=1.27.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_api-1.45.2-py3-none-any.whl.metadata (1.4 kB)
Collecting opentelemetry-exporter-otlp>=1.27.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_exporter_otlp-1.45.2-py3-none-any.whl.metadata (2.4 kB)
Collecting opentelemetry-proto<9999,>=1.27.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_proto-1.45.2-py3-none-any.whl.metadata (2.3 kB)
Collecting packaging>=25.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading packaging-26.3-py3-none-any.whl.metadata (3.5 kB)
Collecting pathspec>=0.9.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pathspec-1.1.1-py3-none-any.whl.metadata (14 kB)
Collecting pendulum>=3.1.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pendulum-3.3.0-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (6.8 kB)
Collecting pluggy>=1.5.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pluggy-1.7.0-py3-none-any.whl.metadata (5.0 kB)
Collecting psutil>=5.8.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading psutil-7.2.2-cp36-abi3-manylinux2010_x86_64.manylinux_2_12_x86_64.manylinux_2_28_x86_64.whl.metadata (22 kB)
Collecting pydantic>=2.12.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pydantic-2.14.2-py3-none-any.whl.metadata (137 kB)
Collecting pygments!=2.19.0,>=2.0.1 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pygments-2.21.0-py3-none-any.whl.metadata (2.5 kB)
Collecting pygtrie>=2.5.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pygtrie-2.6.2-py3-none-any.whl.metadata (12 kB)
Collecting pyjwt>=2.11.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pyjwt-2.15.1-py3-none-any.whl.metadata (3.5 kB)
Collecting python-daemon>=3.0.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading python_daemon-3.1.2-py3-none-any.whl.metadata (4.8 kB)
Collecting python-dateutil>=2.7.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading python_dateutil-2.9.0.post0-py2.py3-none-any.whl.metadata (8.4 kB)
Collecting python-slugify>=5.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading python_slugify-9.1.3-py3-none-any.whl.metadata (12 kB)
Collecting pyyaml>=6.0.3 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pyyaml-6.0.3-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.4 kB)
Collecting requests<3,>=2.32.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading requests-2.34.2-py3-none-any.whl.metadata (4.8 kB)
Collecting rich-argparse>=1.0.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading rich_argparse-1.8.0-py3-none-any.whl.metadata (15 kB)
Collecting rich>=13.6.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading rich-15.0.0-py3-none-any.whl.metadata (18 kB)
Collecting setproctitle>=1.3.3 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading setproctitle-1.3.8-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (10 kB)
Collecting sqlalchemy!=2.1.0,>=2.0.50 (from sqlalchemy[asyncio]!=2.1.0,>=2.0.50->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading sqlalchemy-2.0.55-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (9.7 kB)
Collecting starlette>=1.3.1 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading starlette-1.10.0-py3-none-any.whl.metadata (6.6 kB)
Collecting structlog>=26.1.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading structlog-26.1.0-py3-none-any.whl.metadata (9.7 kB)
Collecting svcs>=25.1.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading svcs-26.2.0-py3-none-any.whl.metadata (6.9 kB)
Collecting tabulate>=0.9.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading tabulate-0.10.0-py3-none-any.whl.metadata (40 kB)
Collecting tenacity>=8.3.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading tenacity-9.1.4-py3-none-any.whl.metadata (1.2 kB)
Collecting termcolor>=3.0.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading termcolor-3.3.0-py3-none-any.whl.metadata (6.5 kB)
Collecting typing-extensions>=4.14.1 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading typing_extensions-4.16.0-py3-none-any.whl.metadata (3.3 kB)
Collecting universal-pathlib>=0.3.8 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading universal_pathlib-0.3.10-py3-none-any.whl.metadata (39 kB)
Collecting uuid6>=2024.7.10 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading uuid6-2025.0.1-py3-none-any.whl.metadata (10 kB)
Collecting uvicorn>=0.37.0 (from apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading uvicorn-0.54.0-py3-none-any.whl.metadata (6.6 kB)
Collecting babel>=2.17.0 (from apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading babel-2.18.0-py3-none-any.whl.metadata (2.2 kB)
Collecting fsspec>=2023.10.0 (from apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading fsspec-2026.9.0-py3-none-any.whl.metadata (10 kB)
Collecting greenback>=1.2.1 (from apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading greenback-1.3.0-py3-none-any.whl.metadata (9.8 kB)
Collecting truststore>=0.10.0 (from apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading truststore-0.10.5-py3-none-any.whl.metadata (4.5 kB)
Collecting Mako (from alembic<2.0,>=1.13.1->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading mako-1.4.3-py3-none-any.whl.metadata (2.9 kB)
Collecting protobuf<8.0,>=5.0 (from opentelemetry-proto<9999,>=1.27.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading protobuf-6.33.6-cp39-abi3-manylinux2014_x86_64.whl.metadata (593 bytes)
Collecting charset_normalizer<4,>=2 (from requests<3,>=2.32.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading charset_normalizer-3.5.2-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (46 kB)
Collecting idna<4,>=2.5 (from requests<3,>=2.32.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading idna-3.20-py3-none-any.whl.metadata (7.2 kB)
Collecting urllib3<3,>=1.26 (from requests<3,>=2.32.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading urllib3-2.8.0-py3-none-any.whl.metadata (7.4 kB)
Collecting certifi>=2023.5.7 (from requests<3,>=2.32.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading certifi-2026.10.23-py3-none-any.whl.metadata (2.5 kB)
Collecting psycopg>=3.2.9 (from psycopg[binary]>=3.2.9; python_version < "3.14"->apache-airflow-providers-postgres)
  Downloading psycopg-3.3.6-py3-none-any.whl.metadata (4.4 kB)
Collecting psycopg2-binary>=2.9.9 (from apache-airflow-providers-postgres)
  Downloading psycopg2_binary-2.9.13-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (4.9 kB)
Collecting asyncpg>=0.30.0 (from apache-airflow-providers-postgres)
  Downloading asyncpg-0.32.0-cp312-cp312-manylinux_2_28_x86_64.whl.metadata (4.4 kB)
Collecting iniconfig>=2 (from pytest)
  Downloading iniconfig-2.3.1-py3-none-any.whl.metadata (2.8 kB)
Collecting sqlparse>=0.5.1 (from apache-airflow-providers-common-sql>=1.28.1->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading sqlparse-0.6.1-py3-none-any.whl.metadata (6.9 kB)
Collecting more-itertools>=9.0.0 (from apache-airflow-providers-common-sql>=1.28.1->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading more_itertools-11.2.1-py3-none-any.whl.metadata (42 kB)
Collecting aiosmtplib>=0.1.6 (from apache-airflow-providers-smtp>=3.2.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading aiosmtplib-5.1.3-py3-none-any.whl.metadata (3.6 kB)
Collecting typing-inspection>=0.4.0 (from cadwyn>=8.1.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading typing_inspection-0.4.4-py3-none-any.whl.metadata (2.6 kB)
Collecting cffi>=2.0.0 (from cryptography>=44.0.3->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading cffi-2.1.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (2.5 kB)
Collecting pycparser (from cffi>=2.0.0->cryptography>=44.0.3->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pycparser-3.12-py3-none-any.whl.metadata (9.7 kB)
Collecting wrapt<3,>=1.16 (from deprecated>=1.2.13->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading wrapt-2.5.2-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (7.6 kB)
Collecting annotated-doc>=0.0.2 (from fastapi>=0.142.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading annotated_doc-0.0.5-py3-none-any.whl.metadata (6.5 kB)
Collecting opentelemetry-sdk>=1.44.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_sdk-1.45.2-py3-none-any.whl.metadata (1.6 kB)
Collecting opentelemetry-exporter-otlp-proto-http>=1.44.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_exporter_otlp_proto_http-1.45.2-py3-none-any.whl.metadata (3.0 kB)
Collecting fastapi-cli>=0.0.32 (from fastapi-cli[standard-no-fastapi-cloud-cli]>=0.0.32; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading fastapi_cli-0.0.32-py3-none-any.whl.metadata (6.7 kB)
Collecting httpx<1.0.0,>=0.23.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading httpx-0.28.1-py3-none-any.whl.metadata (7.1 kB)
Collecting python-multipart>=0.0.18 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading python_multipart-0.0.33-py3-none-any.whl.metadata (6.3 kB)
Collecting email-validator>=2.0.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading email_validator-2.3.0-py3-none-any.whl.metadata (26 kB)
Collecting pydantic-settings>=2.0.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pydantic_settings-2.16.2-py3-none-any.whl.metadata (4.0 kB)
Collecting pydantic-extra-types>=2.0.0 (from fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pydantic_extra_types-2.11.1-py3-none-any.whl.metadata (4.2 kB)
Collecting anyio (from httpx<1.0.0,>=0.23.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading anyio-4.16.0-py3-none-any.whl.metadata (4.7 kB)
Collecting httpcore==1.* (from httpx<1.0.0,>=0.23.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading httpcore-1.0.9-py3-none-any.whl.metadata (21 kB)
Collecting h11>=0.16 (from httpcore==1.*->httpx<1.0.0,>=0.23.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading h11-0.16.0-py3-none-any.whl.metadata (8.3 kB)
Collecting dnspython>=2.0.0 (from email-validator>=2.0.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading dnspython-2.9.1-py3-none-any.whl.metadata (5.8 kB)
Collecting typer>=0.16.0 (from fastapi-cli>=0.0.32->fastapi-cli[standard-no-fastapi-cloud-cli]>=0.0.32; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading typer-0.27.3-py3-none-any.whl.metadata (16 kB)
Collecting rich-toolkit>=0.14.8 (from fastapi-cli>=0.0.32->fastapi-cli[standard-no-fastapi-cloud-cli]>=0.0.32; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading rich_toolkit-0.20.6-py3-none-any.whl.metadata (3.0 kB)
Collecting greenlet!=0.4.17 (from greenback>=1.2.1->apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading greenlet-3.5.6-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl.metadata (3.8 kB)
Collecting sniffio (from greenback>=1.2.1->apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading sniffio-1.3.1-py3-none-any.whl.metadata (3.9 kB)
Collecting outcome (from greenback>=1.2.1->apache-airflow-task-sdk==1.4.0->apache-airflow==3.4.0)
  Downloading outcome-1.3.0.post0-py2.py3-none-any.whl.metadata (2.6 kB)
Collecting httpcore2==2.16.0 (from httpx2>=2.0.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading httpcore2-2.16.0-py3-none-any.whl.metadata (27 kB)
Collecting zipp>=3.20 (from importlib-metadata>=7.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading zipp-4.1.2-py3-none-any.whl.metadata (3.6 kB)
Collecting arrow>=0.15.0 (from isoduration>=20.11.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading arrow-1.4.0-py3-none-any.whl.metadata (7.7 kB)
Collecting tzdata (from arrow>=0.15.0->isoduration>=20.11.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading tzdata-2026.6-py2.py3-none-any.whl.metadata (1.4 kB)
Collecting MarkupSafe>=2.0 (from jinja2>=3.1.5->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading markupsafe-3.0.4-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (2.7 kB)
Collecting jsonschema-specifications>=2023.03.6 (from jsonschema>=4.19.1->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl.metadata (2.9 kB)
Collecting referencing>=0.28.4 (from jsonschema>=4.19.1->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading referencing-0.37.0-py3-none-any.whl.metadata (2.8 kB)
Collecting rpds-py>=0.25.0 (from jsonschema>=4.19.1->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading rpds_py-2026.9.1-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (4.1 kB)
Collecting wirerope>=0.4.7 (from methodtools>=0.4.7->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading wirerope-1.0.0-py2.py3-none-any.whl.metadata (3.3 kB)
Collecting opentelemetry-exporter-otlp-proto-grpc==1.45.2 (from opentelemetry-exporter-otlp>=1.27.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_exporter_otlp_proto_grpc-1.45.2-py3-none-any.whl.metadata (2.6 kB)
Collecting googleapis-common-protos~=1.57 (from opentelemetry-exporter-otlp-proto-grpc==1.45.2->opentelemetry-exporter-otlp>=1.27.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading googleapis_common_protos-1.76.0-py3-none-any.whl.metadata (8.5 kB)
Collecting grpcio<2.0.0,>=1.63.2 (from opentelemetry-exporter-otlp-proto-grpc==1.45.2->opentelemetry-exporter-otlp>=1.27.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading grpcio-1.85.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (3.8 kB)
Collecting opentelemetry-exporter-otlp-common==0.66b2 (from opentelemetry-exporter-otlp-proto-grpc==1.45.2->opentelemetry-exporter-otlp>=1.27.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_exporter_otlp_common-0.66b2-py3-none-any.whl.metadata (1.9 kB)
Collecting opentelemetry-exporter-otlp-proto-common==1.45.2 (from opentelemetry-exporter-otlp-proto-grpc==1.45.2->opentelemetry-exporter-otlp>=1.27.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_exporter_otlp_proto_common-1.45.2-py3-none-any.whl.metadata (1.8 kB)
Collecting opentelemetry-exporter-http-transport==0.66b2 (from opentelemetry-exporter-http-transport[requests]==0.66b2->opentelemetry-exporter-otlp-proto-http>=1.44.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_exporter_http_transport-0.66b2-py3-none-any.whl.metadata (2.3 kB)
Collecting opentelemetry-semantic-conventions==0.66b2 (from opentelemetry-sdk>=1.44.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading opentelemetry_semantic_conventions-0.66b2-py3-none-any.whl.metadata (2.4 kB)
Collecting psycopg-binary==3.3.6 (from psycopg[binary]>=3.2.9; python_version < "3.14"->apache-airflow-providers-postgres)
  Downloading psycopg_binary-3.3.6-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (2.7 kB)
Collecting annotated-types>=0.6.0 (from pydantic>=2.12.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading annotated_types-0.8.0-py3-none-any.whl.metadata (15 kB)
Collecting pydantic-core==2.50.2 (from pydantic>=2.12.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pydantic_core-2.50.2-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl.metadata (6.5 kB)
Collecting python-dotenv>=1.2.2 (from pydantic-settings>=2.0.0->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading python_dotenv-1.2.4-py3-none-any.whl.metadata (29 kB)
Collecting six>=1.5 (from python-dateutil>=2.7.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading six-1.17.0-py2.py3-none-any.whl.metadata (1.7 kB)
Collecting text-unidecode>=1.3 (from python-slugify>=5.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading text_unidecode-1.3-py2.py3-none-any.whl.metadata (2.4 kB)
Collecting markdown-it-py>=2.2.0 (from rich>=13.6.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading markdown_it_py-4.2.0-py3-none-any.whl.metadata (7.4 kB)
Collecting mdurl~=0.1 (from markdown-it-py>=2.2.0->rich>=13.6.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading mdurl-0.1.2-py3-none-any.whl.metadata (1.6 kB)
Collecting click>=8.1.7 (from rich-toolkit>=0.14.8->fastapi-cli>=0.0.32->fastapi-cli[standard-no-fastapi-cloud-cli]>=0.0.32; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading click-8.5.0-py3-none-any.whl.metadata (2.6 kB)
Collecting shellingham>=1.3.0 (from typer>=0.16.0->fastapi-cli>=0.0.32->fastapi-cli[standard-no-fastapi-cloud-cli]>=0.0.32; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading shellingham-1.5.4-py2.py3-none-any.whl.metadata (3.5 kB)
Collecting pathlib-abc<0.6.0,>=0.5.1 (from universal-pathlib>=0.3.8->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading pathlib_abc-0.5.2-py3-none-any.whl.metadata (4.6 kB)
Collecting httptools>=0.8.0 (from uvicorn[standard]>=0.12.0; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading httptools-0.9.0-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (3.5 kB)
Collecting uvloop>=0.15.1 (from uvicorn[standard]>=0.12.0; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading uvloop-0.23.0-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl.metadata (5.1 kB)
Collecting watchfiles>=0.20 (from uvicorn[standard]>=0.12.0; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading watchfiles-1.3.0-cp310-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl.metadata (4.9 kB)
Collecting websockets>=13.0 (from uvicorn[standard]>=0.12.0; extra == "standard-no-fastapi-cloud-cli"->fastapi[standard-no-fastapi-cloud-cli]>=0.142.0->apache-airflow-core==3.4.0->apache-airflow==3.4.0)
  Downloading websockets-17.4-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl.metadata (6.3 kB)
Downloading apache_airflow-3.4.0-py3-none-any.whl (13 kB)
Downloading apache_airflow_core-3.4.0-py3-none-any.whl (9.8 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 9.8/9.8 MB 134.6 MB/s  0:00:00
Downloading apache_airflow_task_sdk-1.4.0-py3-none-any.whl (737 kB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 737.4/737.4 kB 144.8 MB/s  0:00:00
Downloading alembic-1.20.1-py3-none-any.whl (270 kB)
Downloading opentelemetry_proto-1.45.2-py3-none-any.whl (72 kB)
Downloading protobuf-6.33.6-cp39-abi3-manylinux2014_x86_64.whl (323 kB)
Downloading requests-2.34.2-py3-none-any.whl (73 kB)
Downloading charset_normalizer-3.5.2-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (257 kB)
Downloading idna-3.20-py3-none-any.whl (69 kB)
Downloading urllib3-2.8.0-py3-none-any.whl (135 kB)
Downloading apache_airflow_providers_postgres-7.1.1-py3-none-any.whl (25 kB)
Downloading pytest-9.2.0-py3-none-any.whl (411 kB)
Downloading pluggy-1.7.0-py3-none-any.whl (27 kB)
Downloading a2wsgi-1.10.10-py3-none-any.whl (17 kB)
Downloading aiosqlite-0.22.1-py3-none-any.whl (17 kB)
Downloading apache_airflow_providers_common_compat-1.23.0-py3-none-any.whl (52 kB)
Downloading apache_airflow_providers_common_io-1.11.0-py3-none-any.whl (23 kB)
Downloading apache_airflow_providers_common_sql-2.4.0-py3-none-any.whl (103 kB)
Downloading apache_airflow_providers_smtp-3.2.0-py3-none-any.whl (30 kB)
Downloading aiosmtplib-5.1.3-py3-none-any.whl (30 kB)
Downloading apache_airflow_providers_standard-1.21.0-py3-none-any.whl (164 kB)
Downloading argcomplete-3.7.2-py3-none-any.whl (43 kB)
Downloading asgiref-3.13.0-py3-none-any.whl (27 kB)
Downloading asyncpg-0.32.0-cp312-cp312-manylinux_2_28_x86_64.whl (3.8 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 3.8/3.8 MB 185.4 MB/s  0:00:00
Downloading attrs-26.1.0-py3-none-any.whl (67 kB)
Downloading babel-2.18.0-py3-none-any.whl (10.2 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 10.2/10.2 MB 363.2 MB/s  0:00:00
Downloading cachetools-7.2.8-py3-none-any.whl (19 kB)
Downloading cadwyn-8.2.0-py3-none-any.whl (135 kB)
Downloading certifi-2026.10.23-py3-none-any.whl (135 kB)
Downloading colorlog-6.12.0-py3-none-any.whl (12 kB)
Downloading cron_descriptor-2.2.1-py3-none-any.whl (76 kB)
Downloading croniter-6.2.4-py3-none-any.whl (46 kB)
Downloading cryptography-50.0.2-cp311-abi3-manylinux_2_34_x86_64.whl (4.8 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.8/4.8 MB 360.0 MB/s  0:00:00
Downloading cffi-2.1.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (221 kB)
Downloading deprecated-3.0.1-py3-none-any.whl (22 kB)
Downloading wrapt-2.5.2-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (250 kB)
Downloading dill-0.4.1-py3-none-any.whl (120 kB)
Downloading fastapi-0.162.0-py3-none-any.whl (148 kB)
Downloading annotated_doc-0.0.5-py3-none-any.whl (5.3 kB)
Downloading httpx-0.28.1-py3-none-any.whl (73 kB)
Downloading httpcore-1.0.9-py3-none-any.whl (78 kB)
Downloading email_validator-2.3.0-py3-none-any.whl (35 kB)
Downloading dnspython-2.9.1-py3-none-any.whl (360 kB)
Downloading fastapi_cli-0.0.32-py3-none-any.whl (14 kB)
Downloading fsspec-2026.9.0-py3-none-any.whl (221 kB)
Downloading greenback-1.3.0-py3-none-any.whl (29 kB)
Downloading greenlet-3.5.6-cp312-cp312-manylinux_2_24_x86_64.manylinux_2_28_x86_64.whl (621 kB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 621.4/621.4 kB 122.4 MB/s  0:00:00
Downloading h11-0.16.0-py3-none-any.whl (37 kB)
Downloading httpx2-2.16.0-py3-none-any.whl (97 kB)
Downloading httpcore2-2.16.0-py3-none-any.whl (85 kB)
Downloading anyio-4.16.0-py3-none-any.whl (134 kB)
Downloading importlib_metadata-8.9.0-py3-none-any.whl (27 kB)
Downloading iniconfig-2.3.1-py3-none-any.whl (7.6 kB)
Downloading isoduration-20.11.0-py3-none-any.whl (11 kB)
Downloading arrow-1.4.0-py3-none-any.whl (68 kB)
Downloading itsdangerous-2.2.0-py3-none-any.whl (16 kB)
Downloading jinja2-3.1.6-py3-none-any.whl (134 kB)
Downloading jsonschema-4.26.0-py3-none-any.whl (90 kB)
Downloading jsonschema_specifications-2025.9.1-py3-none-any.whl (18 kB)
Downloading lazy_object_proxy-1.13.0-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (71 kB)
Downloading libcst-1.9.0-cp312-cp312-manylinux_2_28_x86_64.whl (2.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.3/2.3 MB 225.3 MB/s  0:00:00
Downloading linkify_it_py-2.2.0-py3-none-any.whl (21 kB)
Downloading lockfile-0.12.2-py2.py3-none-any.whl (13 kB)
Downloading markupsafe-3.0.4-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (22 kB)
Downloading methodtools-0.4.7-py2.py3-none-any.whl (4.0 kB)
Downloading more_itertools-11.2.1-py3-none-any.whl (74 kB)
Downloading msgspec-0.22.0-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (230 kB)
Downloading natsort-8.4.0-py3-none-any.whl (38 kB)
Downloading opentelemetry_api-1.45.2-py3-none-any.whl (60 kB)
Downloading opentelemetry_exporter_otlp-1.45.2-py3-none-any.whl (6.7 kB)
Downloading opentelemetry_exporter_otlp_proto_grpc-1.45.2-py3-none-any.whl (19 kB)
Downloading opentelemetry_exporter_otlp_common-0.66b2-py3-none-any.whl (12 kB)
Downloading opentelemetry_exporter_otlp_proto_common-1.45.2-py3-none-any.whl (15 kB)
Downloading opentelemetry_exporter_otlp_proto_http-1.45.2-py3-none-any.whl (22 kB)
Downloading opentelemetry_exporter_http_transport-0.66b2-py3-none-any.whl (12 kB)
Downloading googleapis_common_protos-1.76.0-py3-none-any.whl (307 kB)
Downloading grpcio-1.85.1-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (7.4 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 7.4/7.4 MB 211.0 MB/s  0:00:00
Downloading opentelemetry_sdk-1.45.2-py3-none-any.whl (141 kB)
Downloading opentelemetry_semantic_conventions-0.66b2-py3-none-any.whl (206 kB)
Downloading typing_extensions-4.16.0-py3-none-any.whl (45 kB)
Downloading packaging-26.3-py3-none-any.whl (129 kB)
Downloading pathspec-1.1.1-py3-none-any.whl (57 kB)
Downloading pendulum-3.3.0-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (341 kB)
Downloading psutil-7.2.2-cp36-abi3-manylinux2010_x86_64.manylinux_2_12_x86_64.manylinux_2_28_x86_64.whl (155 kB)
Downloading psycopg-3.3.6-py3-none-any.whl (215 kB)
Downloading psycopg2_binary-2.9.13-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (4.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.3/4.3 MB 339.0 MB/s  0:00:00
Downloading psycopg_binary-3.3.6-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (5.2 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 5.2/5.2 MB 294.4 MB/s  0:00:00
Downloading pydantic-2.14.2-py3-none-any.whl (490 kB)
Downloading pydantic_core-2.50.2-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.whl (2.2 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 2.2/2.2 MB 149.4 MB/s  0:00:00
Downloading annotated_types-0.8.0-py3-none-any.whl (13 kB)
Downloading pydantic_extra_types-2.11.1-py3-none-any.whl (79 kB)
Downloading pydantic_settings-2.16.2-py3-none-any.whl (81 kB)
Downloading pygments-2.21.0-py3-none-any.whl (1.3 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 1.3/1.3 MB 164.3 MB/s  0:00:00
Downloading pygtrie-2.6.2-py3-none-any.whl (33 kB)
Downloading pyjwt-2.15.1-py3-none-any.whl (33 kB)
Downloading python_daemon-3.1.2-py3-none-any.whl (30 kB)
Downloading python_dateutil-2.9.0.post0-py2.py3-none-any.whl (229 kB)
Downloading python_dotenv-1.2.4-py3-none-any.whl (23 kB)
Downloading python_multipart-0.0.33-py3-none-any.whl (32 kB)
Downloading python_slugify-9.1.3-py3-none-any.whl (16 kB)
Downloading pyyaml-6.0.3-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (807 kB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 807.9/807.9 kB 158.6 MB/s  0:00:00
Downloading referencing-0.37.0-py3-none-any.whl (26 kB)
Downloading rich-15.0.0-py3-none-any.whl (310 kB)
Downloading markdown_it_py-4.2.0-py3-none-any.whl (91 kB)
Downloading mdurl-0.1.2-py3-none-any.whl (10.0 kB)
Downloading rich_argparse-1.8.0-py3-none-any.whl (25 kB)
Downloading rich_toolkit-0.20.6-py3-none-any.whl (39 kB)
Downloading click-8.5.0-py3-none-any.whl (125 kB)
Downloading rpds_py-2026.9.1-cp312-cp312-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (371 kB)
Downloading setproctitle-1.3.8-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (32 kB)
Downloading six-1.17.0-py2.py3-none-any.whl (11 kB)
Downloading sqlalchemy-2.0.55-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (3.5 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 3.5/3.5 MB 234.9 MB/s  0:00:00
Downloading sqlparse-0.6.1-py3-none-any.whl (51 kB)
Downloading starlette-1.10.0-py3-none-any.whl (80 kB)
Downloading structlog-26.1.0-py3-none-any.whl (73 kB)
Downloading svcs-26.2.0-py3-none-any.whl (22 kB)
Downloading tabulate-0.10.0-py3-none-any.whl (39 kB)
Downloading tenacity-9.1.4-py3-none-any.whl (28 kB)
Downloading termcolor-3.3.0-py3-none-any.whl (7.7 kB)
Downloading text_unidecode-1.3-py2.py3-none-any.whl (78 kB)
Downloading truststore-0.10.5-py3-none-any.whl (19 kB)
Downloading typer-0.27.3-py3-none-any.whl (123 kB)
Downloading shellingham-1.5.4-py2.py3-none-any.whl (9.8 kB)
Downloading typing_inspection-0.4.4-py3-none-any.whl (14 kB)
Downloading tzdata-2026.6-py2.py3-none-any.whl (348 kB)
Downloading universal_pathlib-0.3.10-py3-none-any.whl (83 kB)
Downloading pathlib_abc-0.5.2-py3-none-any.whl (19 kB)
Downloading uuid6-2025.0.1-py3-none-any.whl (7.0 kB)
Downloading uvicorn-0.54.0-py3-none-any.whl (87 kB)
Downloading httptools-0.9.0-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (552 kB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 552.8/552.8 kB 82.8 MB/s  0:00:00
Downloading uvloop-0.23.0-cp312-cp312-manylinux2014_x86_64.manylinux_2_17_x86_64.manylinux_2_28_x86_64.whl (4.5 MB)
   ━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━ 4.5/4.5 MB 342.9 MB/s  0:00:00
Downloading watchfiles-1.3.0-cp310-abi3-manylinux_2_17_x86_64.manylinux2014_x86_64.whl (458 kB)
Downloading websockets-17.4-cp312-cp312-manylinux1_x86_64.manylinux_2_28_x86_64.manylinux_2_5_x86_64.whl (226 kB)
Downloading wirerope-1.0.0-py2.py3-none-any.whl (9.2 kB)
Downloading zipp-4.1.2-py3-none-any.whl (10 kB)
Downloading mako-1.4.3-py3-none-any.whl (80 kB)
Downloading outcome-1.3.0.post0-py2.py3-none-any.whl (10 kB)
Downloading pycparser-3.12-py3-none-any.whl (62 kB)
Downloading sniffio-1.3.1-py3-none-any.whl (10 kB)
Installing collected packages: text-unidecode, lockfile, zipp, wrapt, websockets, uvloop, uuid6, urllib3, tzdata, typing-extensions, truststore, termcolor, tenacity, tabulate, structlog, sqlparse, sniffio, six, shellingham, setproctitle, rpds-py, pyyaml, python-slugify, python-multipart, python-dotenv, python-daemon, pyjwt, pygtrie, pygments, pycparser, psycopg2-binary, psycopg-binary, psutil, protobuf, pluggy, pathspec, pathlib-abc, packaging, natsort, msgspec, more-itertools, mdurl, MarkupSafe, linkify-it-py, lazy-object-proxy, itsdangerous, iniconfig, idna, httptools, h11, greenlet, fsspec, dnspython, dill, colorlog, click, charset_normalizer, certifi, cachetools, babel, attrs, asyncpg, asgiref, argcomplete, annotated-types, annotated-doc, aiosqlite, aiosmtplib, a2wsgi, wirerope, uvicorn, universal-pathlib, typing-inspection, svcs, sqlalchemy, requests, referencing, python-dateutil, pytest, pydantic-core, psycopg, outcome, opentelemetry-proto, opentelemetry-api, markdown-it-py, Mako, libcst, jinja2, importlib-metadata, httpcore2, httpcore, grpcio, googleapis-common-protos, email-validator, deprecated, cron-descriptor, cffi, anyio, watchfiles, starlette, rich, pydantic, pendulum, opentelemetry-semantic-conventions, opentelemetry-exporter-otlp-proto-common, opentelemetry-exporter-http-transport, methodtools, jsonschema-specifications, httpx2, httpx, greenback, cryptography, croniter, arrow, alembic, typer, rich-toolkit, rich-argparse, pydantic-settings, pydantic-extra-types, opentelemetry-sdk, jsonschema, isoduration, fastapi, opentelemetry-exporter-otlp-common, fastapi-cli, cadwyn, opentelemetry-exporter-otlp-proto-http, opentelemetry-exporter-otlp-proto-grpc, opentelemetry-exporter-otlp, apache-airflow-providers-standard, apache-airflow-providers-smtp, apache-airflow-providers-common-io, apache-airflow-task-sdk, apache-airflow-core, apache-airflow-providers-common-sql, apache-airflow-providers-common-compat, apache-airflow, apache-airflow-providers-postgres

Successfully installed Mako-1.4.3 MarkupSafe-3.0.4 a2wsgi-1.10.10 aiosmtplib-5.1.3 aiosqlite-0.22.1 alembic-1.20.1 annotated-doc-0.0.5 annotated-types-0.8.0 anyio-4.16.0 apache-airflow-3.4.0 apache-airflow-core-3.4.0 apache-airflow-providers-common-compat-1.23.0 apache-airflow-providers-common-io-1.11.0 apache-airflow-providers-common-sql-2.4.0 apache-airflow-providers-postgres-7.1.1 apache-airflow-providers-smtp-3.2.0 apache-airflow-providers-standard-1.21.0 apache-airflow-task-sdk-1.4.0 argcomplete-3.7.2 arrow-1.4.0 asgiref-3.13.0 asyncpg-0.32.0 attrs-26.1.0 babel-2.18.0 cachetools-7.2.8 cadwyn-8.2.0 certifi-2026.10.23 cffi-2.1.1 charset_normalizer-3.5.2 click-8.5.0 colorlog-6.12.0 cron-descriptor-2.2.1 croniter-6.2.4 cryptography-50.0.2 deprecated-3.0.1 dill-0.4.1 dnspython-2.9.1 email-validator-2.3.0 fastapi-0.162.0 fastapi-cli-0.0.32 fsspec-2026.9.0 googleapis-common-protos-1.76.0 greenback-1.3.0 greenlet-3.5.6 grpcio-1.85.1 h11-0.16.0 httpcore-1.0.9 httpcore2-2.16.0 httptools-0.9.0 httpx-0.28.1 httpx2-2.16.0 idna-3.20 importlib-metadata-8.9.0 iniconfig-2.3.1 isoduration-20.11.0 itsdangerous-2.2.0 jinja2-3.1.6 jsonschema-4.26.0 jsonschema-specifications-2025.9.1 lazy-object-proxy-1.13.0 libcst-1.9.0 linkify-it-py-2.2.0 lockfile-0.12.2 markdown-it-py-4.2.0 mdurl-0.1.2 methodtools-0.4.7 more-itertools-11.2.1 msgspec-0.22.0 natsort-8.4.0 opentelemetry-api-1.45.2 opentelemetry-exporter-http-transport-0.66b2 opentelemetry-exporter-otlp-1.45.2 opentelemetry-exporter-otlp-common-0.66b2 opentelemetry-exporter-otlp-proto-common-1.45.2 opentelemetry-exporter-otlp-proto-grpc-1.45.2 opentelemetry-exporter-otlp-proto-http-1.45.2 opentelemetry-proto-1.45.2 opentelemetry-sdk-1.45.2 opentelemetry-semantic-conventions-0.66b2 outcome-1.3.0.post0 packaging-26.3 pathlib-abc-0.5.2 pathspec-1.1.1 pendulum-3.3.0 pluggy-1.7.0 protobuf-6.33.6 psutil-7.2.2 psycopg-3.3.6 psycopg-binary-3.3.6 psycopg2-binary-2.9.13 pycparser-3.12 pydantic-2.14.2 pydantic-core-2.50.2 pydantic-extra-types-2.11.1 pydantic-settings-2.16.2 pygments-2.21.0 pygtrie-2.6.2 pyjwt-2.15.1 pytest-9.2.0 python-daemon-3.1.2 python-dateutil-2.9.0.post0 python-dotenv-1.2.4 python-multipart-0.0.33 python-slugify-9.1.3 pyyaml-6.0.3 referencing-0.37.0 requests-2.34.2 rich-15.0.0 rich-argparse-1.8.0 rich-toolkit-0.20.6 rpds-py-2026.9.1 setproctitle-1.3.8 shellingham-1.5.4 six-1.17.0 sniffio-1.3.1 sqlalchemy-2.0.55 sqlparse-0.6.1 starlette-1.10.0 structlog-26.1.0 svcs-26.2.0 tabulate-0.10.0 tenacity-9.1.4 termcolor-3.3.0 text-unidecode-1.3 truststore-0.10.5 typer-0.27.3 typing-extensions-4.16.0 typing-inspection-0.4.4 tzdata-2026.6 universal-pathlib-0.3.10 urllib3-2.8.0 uuid6-2025.0.1 uvicorn-0.54.0 uvloop-0.23.0 watchfiles-1.3.0 websockets-17.4 wirerope-1.0.0 wrapt-2.5.2 zipp-4.1.2

[notice] A new release of pip is available: 26.3 -> 26.3.1
[notice] To update, run: pip install --upgrade pip
##[group]Run pytest video-09-alerts-checks-tests/tests team-project/tests -v
pytest video-09-alerts-checks-tests/tests team-project/tests -v
shell: /usr/bin/bash -e {0}
env:
  pythonLocation: /opt/hostedtoolcache/Python/3.12.16/x64
  PKG_CONFIG_PATH: /opt/hostedtoolcache/Python/3.12.16/x64/lib/pkgconfig
  Python_ROOT_DIR: /opt/hostedtoolcache/Python/3.12.16/x64
  Python2_ROOT_DIR: /opt/hostedtoolcache/Python/3.12.16/x64
  Python3_ROOT_DIR: /opt/hostedtoolcache/Python/3.12.16/x64
  LD_LIBRARY_PATH: /opt/hostedtoolcache/Python/3.12.16/x64/lib
##[endgroup]
============================= test session starts ==============================
platform linux -- Python 3.12.16, pytest-9.2.0, pluggy-1.7.0 -- /opt/hostedtoolcache/Python/3.12.16/x64/bin/python
cachedir: .pytest_cache
rootdir: /home/runner/work/airflow-in-motion/airflow-in-motion
plugins: anyio-4.16.0
collecting ... collected 6 items

video-09-alerts-checks-tests/tests/test_dags.py::test_no_import_errors PASSED [ 16%]
video-09-alerts-checks-tests/tests/test_dags.py::test_all_dags_loaded PASSED [ 33%]
video-09-alerts-checks-tests/tests/test_dags.py::test_every_dag_has_tags PASSED [ 50%]
video-09-alerts-checks-tests/tests/test_dags.py::test_ipl_load_order PASSED [ 66%]
team-project/tests/test_team_dags.py::test_no_import_errors FAILED       [ 83%]
team-project/tests/test_team_dags.py::test_every_dag_has_tags PASSED     [100%]

=================================== FAILURES ===================================
____________________________ test_no_import_errors _____________________________

dagbag = <airflow.dag_processing.dagbag.DagBag object at 0x75e7769e0110>

    def test_no_import_errors(dagbag):
>       assert dagbag.import_errors == {}
E       assert {'/home/runne...init__.py)\n'} == {}
E         
E         Left contains 1 more item:
E         {'/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py': 'Traceback '
E                                                                                                  '(most '
E                                                                                                  'recent '
E                                                                                                  'call '
E                                                                                                  'last):\n'
E                                                                                                  '  '
E                                                                                                  'File '
E                                                                                                  '"<frozen '
E                                                                                                  'importlib._bootstrap>", '
E                                                                                                  'line '
E                                                                                                  '488, '
E                                                                                                  'in '
E                                                                                                  '_call_with_frames_removed\n'
E                                                                                                  '  '
E                                                                                                  'File '
E                                                                                                  '"/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py", '
E                                                                                                  'line '
E                                                                                                  '3, '
E                                                                                                  'in '
E                                                                                                  '<module>\n'
E                                                                                                  '    '
E                                                                                                  'from '
E                                                                                                  'airflow.sdk '
E                                                                                                  'import '
E                                                                                                  'dag, '
E                                                                                                  'taks\n'
E                                                                                                  'ImportError: '
E                                                                                                  'cannot '
E                                                                                                  'import '
E                                                                                                  'name '
E                                                                                                  "'taks' "
E                                                                                                  'from '
E                                                                                                  "'airflow.sdk' "
E                                                                                                  '(/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py)\n'}
E         
E         Full diff: (-: missing in left side, +: extra in left side)
E         - {}
E         + {
E         +     '/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py': 'Traceback (most recent call last):\n'
E         +     '  File "<frozen importlib._bootstrap>", line 488, in '
E         +     '_call_with_frames_removed\n'
E         +     '  File '
E         +     '"/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py", '
E         +     'line 3, in <module>\n'
E         +     '    from airflow.sdk import dag, taks\n'
E         +     "ImportError: cannot import name 'taks' from 'airflow.sdk' "
E         +     '(/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py)\n',
E         + }

team-project/tests/test_team_dags.py:16: AssertionError
---------------------------- Captured stdout setup -----------------------------
2026-12-12T20:24:01.030394Z [info     ] Filling up the DagBag from /home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags [airflow.dag_processing.dagbag.DagBag] loc=dagbag.py:583
2026-12-12T20:24:01.031800Z [error    ] Failed to import: /home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py [airflow.sdk.importers.python_importer] loc=python_importer.py:273
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/importers/python_importer.py", line 265, in parse
    loader.exec_module(new_module)
  File "<frozen importlib._bootstrap_external>", line 999, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py", line 3, in <module>
    from airflow.sdk import dag, taks
ImportError: cannot import name 'taks' from 'airflow.sdk' (/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py)
2026-12-12T20:24:01.033171Z [error    ] Error loading DAG from /home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py: cannot import name 'taks' from 'airflow.sdk' (/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py) [airflow.dag_processing.dagbag.DagBag] loc=dagbag.py:439
------------------------------ Captured log setup ------------------------------
ERROR    airflow.sdk.importers.python_importer:python_importer.py:273 Failed to import: /home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py
Traceback (most recent call last):
  File "/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/importers/python_importer.py", line 265, in parse
    loader.exec_module(new_module)
  File "<frozen importlib._bootstrap_external>", line 999, in exec_module
  File "<frozen importlib._bootstrap>", line 488, in _call_with_frames_removed
  File "/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py", line 3, in <module>
    from airflow.sdk import dag, taks
ImportError: cannot import name 'taks' from 'airflow.sdk' (/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py)
=========================== short test summary info ============================
FAILED team-project/tests/test_team_dags.py::test_no_import_errors - assert {'/home/runne...init__.py)\n'} == {}
  
  Left contains 1 more item:
  {'/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py': 'Traceback '
                                                                                           '(most '
                                                                                           'recent '
                                                                                           'call '
                                                                                           'last):\n'
                                                                                           '  '
                                                                                           'File '
                                                                                           '"<frozen '
                                                                                           'importlib._bootstrap>", '
                                                                                           'line '
                                                                                           '488, '
                                                                                           'in '
                                                                                           '_call_with_frames_removed\n'
                                                                                           '  '
                                                                                           'File '
                                                                                           '"/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py", '
                                                                                           'line '
                                                                                           '3, '
                                                                                           'in '
                                                                                           '<module>\n'
                                                                                           '    '
                                                                                           'from '
                                                                                           'airflow.sdk '
                                                                                           'import '
                                                                                           'dag, '
                                                                                           'taks\n'
                                                                                           'ImportError: '
                                                                                           'cannot '
                                                                                           'import '
                                                                                           'name '
                                                                                           "'taks' "
                                                                                           'from '
                                                                                           "'airflow.sdk' "
                                                                                           '(/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py)\n'}
  
  Full diff: (-: missing in left side, +: extra in left side)
  - {}
  + {
  +     '/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py': 'Traceback (most recent call last):\n'
  +     '  File "<frozen importlib._bootstrap>", line 488, in '
  +     '_call_with_frames_removed\n'
  +     '  File '
  +     '"/home/runner/work/airflow-in-motion/airflow-in-motion/team-project/dags/ipl_fours.py", '
  +     'line 3, in <module>\n'
  +     '    from airflow.sdk import dag, taks\n'
  +     "ImportError: cannot import name 'taks' from 'airflow.sdk' "
  +     '(/opt/hostedtoolcache/Python/3.12.16/x64/lib/python3.12/site-packages/airflow/sdk/__init__.py)\n',
  + }
========================= 1 failed, 5 passed in 2.12s ==========================
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
git version 2.56.1
Temporarily overriding HOME='/home/runner/work/_temp/a10492e6-dfd5-4028-8bb8-bc8bb627c83a' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]/usr/bin/git config --global --add safe.directory /home/runner/work/airflow-in-motion/airflow-in-motion
[command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
[command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
http.https://github.com/.extraheader
[command]/usr/bin/git config --local --unset-all http.https://github.com/.extraheader
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
[command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
Cleaning up orphan processes
﻿<?xml version="1.0" encoding="utf-8"?><Error><Code>BlobNotFound</Code><Message>The specified blob does not exist.
RequestId:2fd3ab27-501e-00c8-3177-8a79db000000
Time:2026-12-12T20:27:02.4662772Z</Message></Error>
```
