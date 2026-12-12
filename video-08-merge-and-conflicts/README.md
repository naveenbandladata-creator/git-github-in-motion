# Episode 8: Merge and your first conflict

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
$ git add chai.md && git commit -q -m "Add masala chai"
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
$ git add biryani.md && git commit -q -m "Add chicken biryani"
```

```console
$ git switch -q -c add-dosa
```

Edit `dosa.md` in any text editor so it contains:

```
# Dosa

- 3 cups rice
- 1 cup urad dal
- salt

Soak 6 hours. Grind. Ferment overnight.
```

```console
$ git add dosa.md && git commit -q -m "Add dosa"
```

```console
$ git switch -q main
```

```console
$ git log --oneline --graph --all --decorate
* cdfa093 (add-dosa) Add dosa
* 83bef08 (HEAD -> main) Add chicken biryani
* da95bc8 Add masala chai
```

```console
$ git merge add-dosa
Updating 83bef08..cdfa093
Fast-forward
 dosa.md | 7 +++++++
 1 file changed, 7 insertions(+)
 create mode 100644 dosa.md
```

```console
$ git log --oneline --graph --all --decorate
* cdfa093 (HEAD -> main, add-dosa) Add dosa
* 83bef08 Add chicken biryani
* da95bc8 Add masala chai
```

```console
$ git branch -d add-dosa
Deleted branch add-dosa (was cdfa093).
```

```console
$ git switch -c my-chai
Switched to a new branch 'my-chai'
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 1 tsp sugar
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git commit -q -am "Less sugar (me)"
```

```console
$ git switch main
Switched to branch 'main'
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 3 tsp sugar
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git commit -q -am "More sugar (Mom)"
```

```console
$ git log --oneline --graph --all --decorate
* b81f54d (HEAD -> main) More sugar (Mom)
| * c400b31 (my-chai) Less sugar (me)
|/  
* cdfa093 Add dosa
* 83bef08 Add chicken biryani
* da95bc8 Add masala chai
```

```console
$ git merge my-chai
Auto-merging chai.md
CONFLICT (content): Merge conflict in chai.md
Automatic merge failed; fix conflicts and then commit the result.
```  (exit code 1)

```console
$ git status
On branch main
You have unmerged paths.
  (fix conflicts and run "git commit")
  (use "git merge --abort" to abort the merge)

Unmerged paths:
  (use "git add <file>..." to mark resolution)
	both modified:   chai.md

no changes added to commit (use "git add" and/or "git commit -a")
```

```console
$ cat chai.md
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
<<<<<<< HEAD
- 3 tsp sugar
=======
- 1 tsp sugar
>>>>>>> my-chai
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 2 tsp sugar (1 tsp for Naveen)
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git add chai.md
```

```console
$ git commit -m "Merge my-chai: sugar for everyone"
[main 7c860c6] Merge my-chai: sugar for everyone
```

```console
$ git log --oneline --graph --all --decorate
*   7c860c6 (HEAD -> main) Merge my-chai: sugar for everyone
|\  
| * c400b31 (my-chai) Less sugar (me)
* | b81f54d More sugar (Mom)
|/  
* cdfa093 Add dosa
* 83bef08 Add chicken biryani
* da95bc8 Add masala chai
```

```console
$ git switch -q -c more-rice
```

Edit `biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 600 g basmati rice
- 750 g chicken
- 2 onions
- 1 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git commit -q -am "More rice"
```

```console
$ git switch -q main
```

Edit `biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 500 g basmati rice
- 750 g chicken
- 2 onions
- 1 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 30 minutes.
```

```console
$ git commit -q -am "Longer dum"
```

```console
$ git merge -m "Merge more-rice" more-rice
Auto-merging biryani.md
Merge made by the 'ort' strategy.
 biryani.md | 2 +-
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ grep -E "rice|Dum" biryani.md
- 600 g basmati rice
Cook rice 70%. Layer with chicken masala. Dum 30 minutes.
```
