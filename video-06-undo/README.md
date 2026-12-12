# Episode 6: Undo mistakes safely: restore, amend, revert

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

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 10 tsp sugar
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git status --short
 M chai.md
```

```console
$ git restore chai.md
```

```console
$ git status --short
```

```console
$ grep sugar chai.md
- 2 tsp sugar
Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 10 tsp sugar
- 1 pinch cardamom

Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git add chai.md
```

```console
$ git status --short
M  chai.md
```

```console
$ git restore --staged chai.md
```

```console
$ git status --short
 M chai.md
```

```console
$ git restore chai.md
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
$ git add dosa.md
```

```console
$ git commit -q -m "Add dsoa"
```

```console
$ git log --oneline -1
0c0e68f Add dsoa
```

```console
$ git commit --amend -m "Add dosa"
[main c16922a] Add dosa
 Date: Sat Dec 12 08:20:04 2026 +0000
 1 file changed, 7 insertions(+)
 create mode 100644 dosa.md
```

```console
$ git log --oneline
c16922a Add dosa
83bef08 Add chicken biryani
da95bc8 Add masala chai
```

Edit `biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 500 g basmati rice
- 750 g paneer
- 2 onions
- 1 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git commit -q -am "Make biryani with paneer"
```

```console
$ git log --oneline
9f4eed6 Make biryani with paneer
c16922a Add dosa
83bef08 Add chicken biryani
da95bc8 Add masala chai
```

```console
$ git revert --no-edit HEAD
[main 32319f6] Revert "Make biryani with paneer"
 Date: Sat Dec 12 08:20:04 2026 +0000
 1 file changed, 1 insertion(+), 1 deletion(-)
```

```console
$ git log --oneline
32319f6 Revert "Make biryani with paneer"
9f4eed6 Make biryani with paneer
c16922a Add dosa
83bef08 Add chicken biryani
da95bc8 Add masala chai
```

```console
$ grep chicken biryani.md
- 750 g chicken
Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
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
$ git status --short
 M chai.md
```

```console
$ git reset --hard
HEAD is now at 32319f6 Revert "Make biryani with paneer"
```

```console
$ grep ginger chai.md
```  (exit code 1)
