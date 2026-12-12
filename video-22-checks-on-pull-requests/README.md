# Episode 22: Checks on every pull request

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.


Edit `.github/workflows/check-recipes.yml` in any text editor so it contains:

```
name: Check recipes
on: pull_request
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - name: Every recipe has a title, ingredients and a method
        run: python3 .github/check_recipes.py
```

Edit `.github/check_recipes.py` in any text editor so it contains:

```
import glob, sys
bad = 0
for f in sorted(glob.glob('*.md')):
    if f == 'README.md':
        continue
    lines = [l.rstrip() for l in open(f) if l.strip()]
    ok = (lines and lines[0].startswith('# ')
          and any(l.startswith('- ') for l in lines)
          and any(not l.startswith(('#', '- ')) for l in lines))
    print(('ok    ' if ok else 'FAIL  ') + f)
    bad += not ok
if bad:
    print(bad, 'recipe(s) need a title, ingredients (- lines) and a method')
sys.exit(1 if bad else 0)
```

```console
$ python3 .github/check_recipes.py
ok    biryani.md
ok    chai.md
ok    dosa.md
ok    paneer.md
ok    rasam.md
```

```console
$ git log --oneline -1
c842fc7 Check every recipe on pull requests
```

```console
$ git switch -c upma-recipe
Switched to a new branch 'upma-recipe'
```

Edit `upma.md` in any text editor so it contains:

```
# Upma

Roast rava. Add water and salt. Cook 5 minutes.
```

```console
$ git add upma.md && git commit -q -m "Add upma"
```

```console
$ git push -u origin upma-recipe
branch 'upma-recipe' set up to track 'origin/upma-recipe'.
remote: 
remote: Create a pull request for 'upma-recipe' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/upma-recipe        
remote: 
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 * [new branch]      upma-recipe -> upma-recipe
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls -f title="Add upma" -f head=upma-recipe -f base=main -f body="Quick breakfast recipe." --jq .number
6
```

GitHub Actions run: **Check recipes** (pull_request) -> failure  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48995970360

Edit `upma.md` in any text editor so it contains:

```
# Upma

- 1 cup rava
- 2 cups water
- 1 tsp salt

Roast rava. Add water and salt. Cook 5 minutes.
```

```console
$ git commit -q -am "Add upma ingredients"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   110b46b..a876715  upma-recipe -> upma-recipe
```

GitHub Actions run: **Check recipes** (pull_request) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48996012740

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls/6/merge -X PUT -f merge_method=merge --jq .message
Pull Request successfully merged
```


Real Actions log (`gh22_bad.log`, timestamps removed):

```text
Current runner version: '2.338.2'
##[group]Runner Image Provisioner
Hosted Compute Agent
Version: 20261111.635
Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Build Date: 2026-11-11T01:49:01Z
Worker ID: {7c6d0ca6-9dc7-45f4-aba2-b152f40b86ac}
Region: us-west-2
Cloud: AWS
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
Complete job name: check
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
Temporarily overriding HOME='/home/runner/work/_temp/1bf976e1-553f-40ab-9712-b31581f39cdf' before making global git config changes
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
[command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +80398036216d793034463f2ea633876ebb905dfe:refs/remotes/pull/6/merge
From https://github.com/naveenbandladata-creator/family-recipe-book
 * [new ref]         80398036216d793034463f2ea633876ebb905dfe -> pull/6/merge
##[endgroup]
##[group]Determining the checkout info
##[endgroup]
[command]/usr/bin/git sparse-checkout disable
[command]/usr/bin/git config --local --unset-all extensions.worktreeConfig
##[group]Checking out the ref
[command]/usr/bin/git checkout --progress --force refs/remotes/pull/6/merge
Note: switching to 'refs/remotes/pull/6/merge'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

Or undo this operation with:

  git switch -

Turn off this advice by setting config variable advice.detachedHead to false

HEAD is now at 8039803 Merge 110b46b5b91624d2ffcd904c3c3e8cd1445fb287 into c842fc77b14327d48962aec2e1444d2b7e744a22
##[endgroup]
[command]/usr/bin/git log -1 --format=%H
80398036216d793034463f2ea633876ebb905dfe
##[group]Run python3 .github/check_recipes.py
python3 .github/check_recipes.py
shell: /usr/bin/bash -e {0}
##[endgroup]
ok    biryani.md
ok    chai.md
ok    dosa.md
ok    paneer.md
ok    rasam.md
FAIL  upma.md
1 recipe(s) need a title, ingredients (- lines) and a method
##[error]Process completed with exit code 1.
Post job cleanup.
[command]/usr/bin/git version
git version 2.56.1
Temporarily overriding HOME='/home/runner/work/_temp/444c03a1-eed2-4d80-a0d7-5ae1916f0ec4' before making global git config changes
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

Real Actions log (`gh22_ok.log`, timestamps removed):

```text
Current runner version: '2.338.2'
##[group]Runner Image Provisioner
Hosted Compute Agent
Version: 20261111.635
Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Build Date: 2026-11-11T01:49:01Z
Worker ID: {5e2caafd-2ab7-4064-81ea-21996d59f99d}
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
Complete job name: check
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
Temporarily overriding HOME='/home/runner/work/_temp/69925a12-1afe-4a93-b417-4358d7dc471c' before making global git config changes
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
[command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules --depth=1 origin +75b21d77695466a73b1d48ab25834d77a8dcae4c:refs/remotes/pull/6/merge
From https://github.com/naveenbandladata-creator/family-recipe-book
 * [new ref]         75b21d77695466a73b1d48ab25834d77a8dcae4c -> pull/6/merge
##[endgroup]
##[group]Determining the checkout info
##[endgroup]
[command]/usr/bin/git sparse-checkout disable
[command]/usr/bin/git config --local --unset-all extensions.worktreeConfig
##[group]Checking out the ref
[command]/usr/bin/git checkout --progress --force refs/remotes/pull/6/merge
Note: switching to 'refs/remotes/pull/6/merge'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

Or undo this operation with:

  git switch -

Turn off this advice by setting config variable advice.detachedHead to false

HEAD is now at 75b21d7 Merge a87671580cb17ce7f0ff449959db5ba80cf904be into c842fc77b14327d48962aec2e1444d2b7e744a22
##[endgroup]
[command]/usr/bin/git log -1 --format=%H
75b21d77695466a73b1d48ab25834d77a8dcae4c
##[group]Run python3 .github/check_recipes.py
python3 .github/check_recipes.py
shell: /usr/bin/bash -e {0}
##[endgroup]
ok    biryani.md
ok    chai.md
ok    dosa.md
ok    paneer.md
ok    rasam.md
ok    upma.md
Post job cleanup.
[command]/usr/bin/git version
git version 2.56.1
Temporarily overriding HOME='/home/runner/work/_temp/a84acadd-b353-47f9-8c04-c3028c566711' before making global git config changes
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
