# Episode 21: GitHub Actions: your first robot

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.


Edit `.github/workflows/hello.yml` in any text editor so it contains:

```
name: Hello robot
on: push
jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - name: Say hello
        run: echo "Hello from GitHub Actions"
      - name: Count recipes
        run: ls *.md | grep -v README | wc -l
```

```console
$ git add .github/workflows/hello.yml && git commit -q -m "Add a hello robot (GitHub Actions)"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   3fb9758..5903556  main -> main
```

GitHub Actions run: **Hello robot** (push) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48994921662


Real Actions log (`gh21_hello.log`, timestamps removed):

```text
Current runner version: '2.338.2'
##[group]Runner Image Provisioner
Hosted Compute Agent
Version: 20261111.635
Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Build Date: 2026-11-11T01:49:01Z
Worker ID: {429d68e7-ed1c-42cd-b9cb-16a5656e2fd5}
Region: westcentralus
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
Complete job name: hello
##[group]Run actions/checkout@v5
with:
  repository: naveenbandladata-creator/family-recipe-book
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
Syncing repository: naveenbandladata-creator/family-recipe-book
##[group]Getting Git version info
Working directory is '/home/runner/work/family-recipe-book/family-recipe-book'
[command]/usr/bin/git version
git version 2.56.1
##[endgroup]
Temporarily overriding HOME='/home/runner/work/_temp/b6c5aef3-af86-4d88-af94-ecaf24ed70e2' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]/usr/bin/git config --global --add safe.directory /home/runner/work/family-recipe-book/family-recipe-book
Deleting the contents of '/home/runner/work/family-recipe-book/family-recipe-book'
##[group]Initializing the repository
[command]/usr/bin/git init /home/runner/work/family-recipe-book/family-recipe-book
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
Initialized empty Git repository in /home/runner/work/family-recipe-book/family-recipe-book/.git/
[command]/usr/bin/git remote add origin https://github.com/naveenbandladata-creator/family-recipe-book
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
[command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +5903556225811eb8d896f7818b4883ac96ff2544:refs/remotes/origin/main
From https://github.com/naveenbandladata-creator/family-recipe-book
 * [new ref]         5903556225811eb8d896f7818b4883ac96ff2544 -> origin/main
##[endgroup]
##[group]Determining the checkout info
##[endgroup]
[command]/usr/bin/git sparse-checkout disable
[command]/usr/bin/git config --local --unset-all extensions.worktreeConfig
##[group]Checking out the ref
[command]/usr/bin/git checkout --progress --force -B main refs/remotes/origin/main
Switched to a new branch 'main'
branch 'main' set up to track 'origin/main'.
##[endgroup]
[command]/usr/bin/git log -1 --format=%H
5903556225811eb8d896f7818b4883ac96ff2544
##[group]Run echo "Hello from GitHub Actions"
echo "Hello from GitHub Actions"
shell: /usr/bin/bash -e {0}
##[endgroup]
Hello from GitHub Actions
##[group]Run ls *.md | grep -v README | wc -l
ls *.md | grep -v README | wc -l
shell: /usr/bin/bash -e {0}
##[endgroup]
5
Post job cleanup.
[command]/usr/bin/git version
git version 2.56.1
Temporarily overriding HOME='/home/runner/work/_temp/411435b4-7af4-4797-a1ad-6a5a4ffeccc5' before making global git config changes
Adding repository directory to the temporary git global config as a safe directory
[command]/usr/bin/git config --global --add safe.directory /home/runner/work/family-recipe-book/family-recipe-book
[command]/usr/bin/git config --local --name-only --get-regexp core\.sshCommand
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'core\.sshCommand' && git config --local --unset-all 'core.sshCommand' || :"
[command]/usr/bin/git config --local --name-only --get-regexp http\.https\:\/\/github\.com\/\.extraheader
http.https://github.com/.extraheader
[command]/usr/bin/git config --local --unset-all http.https://github.com/.extraheader
[command]/usr/bin/git submodule foreach --recursive sh -c "git config --local --name-only --get-regexp 'http\.https\:\/\/github\.com\/\.extraheader' && git config --local --unset-all 'http.https://github.com/.extraheader' || :"
[command]/usr/bin/git config --local --name-only --get-regexp ^includeIf\.gitdir:
[command]/usr/bin/git submodule foreach --recursive git config --local --show-origin --name-only --get-regexp remote.origin.url
Cleaning up orphan processes
```
