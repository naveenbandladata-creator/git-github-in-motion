# Episode 3: Your first repository: git init, git status

Every command from the video, with the real output we got (git 2.43.0, Linux).
Your IDs (like `3917c8f`) and dates will be different. That is normal: every save point gets its own ID.

Commands run in order, in one terminal. Where a step says "Edit", open the file in any text editor.

```console
$ git config --global user.name "Naveen"
```

```console
$ git config --global user.email "naveen@example.com"
```

```console
$ git config --global init.defaultBranch main
```

```console
$ mkdir recipe-book
```

```console
$ cd recipe-book
```

```console
$ git status
fatal: not a git repository (or any of the parent directories): .git
```  (exit code 128)

```console
$ git init
Initialized empty Git repository in /home/naveen/recipe-book/.git/
```

```console
$ ls -a
.
..
.git
```

```console
$ ls .git
HEAD
branches
config
description
hooks
info
objects
refs
```

```console
$ git status
On branch main

No commits yet

nothing to commit (create/copy files and use "git add" to track)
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
$ git status
On branch main

No commits yet

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	chai.md

nothing added to commit but untracked files present (use "git add" to track)
```

```console
$ git status --short
?? chai.md
```
