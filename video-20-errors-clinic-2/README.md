# Episode 20: Errors clinic 2

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

```console
$ git push -u origin main
error: src refspec main does not match any
error: failed to push some refs to 'https://github.com/naveenbandladata-creator/family-recipe-book.git'
```  (exit code 1)

```console
$ git remote add origin https://github.com/naveenbandladata-creator/family-recipe-book.git
error: remote origin already exists.
```  (exit code 3)

Edit `idli.md` in any text editor so it contains:

```
# Idli

- 2 cups idli rice
- 1 cup urad dal
```

```console
$ git pull origin main
From https://github.com/naveenbandladata-creator/family-recipe-book
 * branch            main       -> FETCH_HEAD
 * [new branch]      main       -> origin/main
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint: 
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint: 
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
```  (exit code 128)

```console
$ git switch -c add-upma
Switched to a new branch 'add-upma'
```

```console
$ git push
fatal: The current branch add-upma has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin add-upma

To have this happen automatically for branches without a tracking
upstream, see 'push.autoSetupRemote' in 'git help config'.
```  (exit code 128)

Edit `../office-book/biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 500 g basmati rice
- 750 g chicken
- 3 onions
- 1 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git -C ../office-book commit -q -am "More onions" && git -C ../office-book push -q
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 1.5 tsp sugar
- 2 pinches cardamom
- 1 small piece ginger

Boil water, add tea, milk, sugar. Simmer 4 minutes.
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'https://github.com/naveenbandladata-creator/family-recipe-book.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```  (exit code 1)

```console
$ git pull
From https://github.com/naveenbandladata-creator/family-recipe-book
   9970c34..1a24bed  main       -> origin/main
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint: 
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint: 
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
```  (exit code 128)

```console
$ git pull --no-rebase
Merge made by the 'ort' strategy.
 biryani.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   1a24bed..7f13499  main -> main
```

```console
$ git log --oneline --graph -5
*   7f13499 Merge branch 'main' of https://github.com/naveenbandladata-creator/family-recipe-book
|\  
| * 1a24bed More onions
* | df3903e Simmer chai longer
|/  
* 9970c34 Add MIT licence text
* 9832e50 Add README and MIT licence
```

```console
$ git pull --no-rebase origin main
From https://github.com/naveenbandladata-creator/family-recipe-book
 * branch            main       -> FETCH_HEAD
   9970c34..7f13499  main       -> origin/main
fatal: refusing to merge unrelated histories
```  (exit code 128)
