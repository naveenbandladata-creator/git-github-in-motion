# Episode 18: Fork

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

```console
$ git clone https://github.com/naveenbandladata-creator/spoon-knife.git
Cloning into 'spoon-knife'...
```

```console
$ git remote -v
origin	https://github.com/naveenbandladata-creator/spoon-knife.git (fetch)
origin	https://github.com/naveenbandladata-creator/spoon-knife.git (push)
```

```console
$ git remote add upstream https://github.com/octocat/Spoon-Knife.git
```

```console
$ git remote -v
origin	https://github.com/naveenbandladata-creator/spoon-knife.git (fetch)
origin	https://github.com/naveenbandladata-creator/spoon-knife.git (push)
upstream	https://github.com/octocat/Spoon-Knife.git (fetch)
upstream	https://github.com/octocat/Spoon-Knife.git (push)
```

```console
$ git fetch upstream
From https://github.com/octocat/Spoon-Knife
 * [new branch]      change-the-title -> upstream/change-the-title
 * [new branch]      main             -> upstream/main
 * [new branch]      test-branch      -> upstream/test-branch
```

```console
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```console
$ git switch -c add-recipe-link
Switched to a new branch 'add-recipe-link'
```

Edit `family-recipe-book.md` in any text editor so it contains:

```
Practice from the Git & GitHub in Motion series:
https://github.com/naveenbandladata-creator/family-recipe-book
```

```console
$ git add family-recipe-book.md && git commit -q -m "Add a link to the Family Recipe Book demo"
```

```console
$ git push -u origin add-recipe-link
branch 'add-recipe-link' set up to track 'origin/add-recipe-link'.
remote: This repository moved. Please use the new location:        
remote:   https://github.com/naveenbandladata-creator/Spoon-Knife.git        
remote: 
remote: Create a pull request for 'add-recipe-link' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/Spoon-Knife/pull/new/add-recipe-link        
remote: 
To https://github.com/naveenbandladata-creator/spoon-knife.git
 * [new branch]      add-recipe-link -> add-recipe-link
```
