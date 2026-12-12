# Episode 10: Errors clinic: 10 real errors

Every command from the video, with the real output we got (git 2.43.0, Linux).
Your IDs (like `3917c8f`) and dates will be different. That is normal: every save point gets its own ID.

Commands run in order, in one terminal. Where a step says "Edit", open the file in any text editor.

```console
$ git config --global init.defaultBranch main
```

```console
$ mkdir recipe-book && cd recipe-book
```

```console
$ git status
fatal: not a git repository (or any of the parent directories): .git
```  (exit code 128)

```console
$ git init -q
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 2 tsp sugar
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git add chai.md
```

```console
$ git commit -m "Add masala chai"
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got 'root@vm.(none)')
```  (exit code 128)

```console
$ git config --global user.name "Naveen"
```

```console
$ git config --global user.email "naveen@example.com"
```

```console
$ git commit -q -m "Add masala chai"
```

```console
$ git add chia.md
fatal: pathspec 'chia.md' did not match any files
```  (exit code 128)

```console
$ git commit -m "save again"
On branch main
nothing to commit, working tree clean
```  (exit code 1)

Edit `biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 500 g basmati rice
- 750 g chicken
- 2 onions
- 1 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git commit -m "Add biryani"
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	biryani.md

nothing added to commit but untracked files present (use "git add" to track)
```  (exit code 1)

```console
$ git add biryani.md && git commit -q -m "Add chicken biryani"
```

```console
$ git switch spicy
fatal: invalid reference: spicy
```  (exit code 128)

```console
$ git switch -q -c spicy && sed -i "s/1 tsp chilli/3 tsp chilli/" biryani.md && git commit -q -am "spicy" && git switch -q main
```

```console
$ sed -i "s/1 tsp chilli/2 tsp chilli/" biryani.md
```

```console
$ git switch spicy
error: Your local changes to the following files would be overwritten by checkout:
	biryani.md
Please commit your changes or stash them before you switch branches.
Aborting
```  (exit code 1)

```console
$ git stash
Saved working directory and index state WIP on main: 5eb5c9e Add chicken biryani
```

```console
$ git switch spicy
Switched to branch 'spicy'
```

```console
$ git switch -q main && git stash pop
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   biryani.md

no changes added to commit (use "git add" and/or "git commit -a")
Dropped refs/stash@{0} (8fd4984ee7dcdc1e6dd45681de5dd345acf4fa60)
```

```console
$ git commit -q -am "medium spicy"
```

```console
$ git merge spicy
Auto-merging biryani.md
CONFLICT (content): Merge conflict in biryani.md
Automatic merge failed; fix conflicts and then commit the result.
```  (exit code 1)

```console
$ git switch spicy
fatal: cannot switch branch while merging
Consider "git merge --quit" or "git worktree add".
```  (exit code 128)

```console
$ git merge --abort
```

```console
$ git status --short
```

```console
$ git log --oneline
416ab0e medium spicy
5eb5c9e Add chicken biryani
e43348d Add masala chai
```

```console
$ git switch e43348d
fatal: a branch is expected, got commit 'e43348d'
hint: If you want to detach HEAD at the commit, try again with the --detach option.
```  (exit code 128)

```console
$ git checkout e43348d
Note: switching to 'e43348d'.

You are in 'detached HEAD' state. You can look around, make experimental
changes and commit them, and you can discard any commits you make in this
state without impacting any branches by switching back to a branch.

If you want to create a new branch to retain commits you create, you may
do so (now or later) by using -c with the switch command. Example:

  git switch -c <new-branch-name>

Or undo this operation with:

  git switch -

Turn off this advice by setting config variable advice.detachedHead to false

HEAD is now at e43348d Add masala chai
```

```console
$ git switch main
Previous HEAD position was e43348d Add masala chai
Switched to branch 'main'
```

```console
$ git branch -d spicy
error: the branch 'spicy' is not fully merged.
If you are sure you want to delete it, run 'git branch -D spicy'
```  (exit code 1)
