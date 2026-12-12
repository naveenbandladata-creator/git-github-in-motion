# Episode 4: Save points: git add + git commit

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
$ mkdir recipe-book && cd recipe-book && git init -q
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
$ git commit -m "Add masala chai"
On branch main

Initial commit

Untracked files:
  (use "git add <file>..." to include in what will be committed)
	chai.md

nothing added to commit but untracked files present (use "git add" to track)
```  (exit code 1)

```console
$ git add chai.md
```

```console
$ git status
On branch main

No commits yet

Changes to be committed:
  (use "git rm --cached <file>..." to unstage)
	new file:   chai.md
```

```console
$ git commit -m "Add masala chai"
[main (root-commit) da95bc8] Add masala chai
 1 file changed, 9 insertions(+)
 create mode 100644 chai.md
```

```console
$ git status
On branch main
nothing to commit, working tree clean
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 2 tsp sugar
- 2 pinches cardamom
- 1 small piece ginger

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git status
On branch main
Changes not staged for commit:
  (use "git add <file>..." to update what will be committed)
  (use "git restore <file>..." to discard changes in working directory)
	modified:   chai.md

no changes added to commit (use "git add" and/or "git commit -a")
```

```console
$ git add chai.md
```

```console
$ git commit -m "More cardamom, add ginger"
[main 28ef190] More cardamom, add ginger
 1 file changed, 2 insertions(+), 1 deletion(-)
```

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
$ git add .
```

```console
$ git commit -m "Add chicken biryani"
[main cc08a48] Add chicken biryani
 1 file changed, 9 insertions(+)
 create mode 100644 biryani.md
```

```console
$ git commit -m "nothing changed"
On branch main
nothing to commit, working tree clean
```  (exit code 1)

```console
$ git log --oneline
cc08a48 Add chicken biryani
28ef190 More cardamom, add ginger
da95bc8 Add masala chai
```
