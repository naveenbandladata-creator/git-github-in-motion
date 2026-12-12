# Episode 7: Branches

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
$ git branch
* main
```

```console
$ git switch -c spicy-biryani
Switched to a new branch 'spicy-biryani'
```

```console
$ git branch
  main
* spicy-biryani
```

Edit `biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 500 g basmati rice
- 750 g chicken
- 2 onions
- 3 tsp chilli powder
- 4 green chillies
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git commit -q -am "Extra spicy biryani"
```

```console
$ grep -c chill biryani.md
2
```

```console
$ git switch main
Switched to branch 'main'
```

```console
$ grep -c chill biryani.md
1
```

```console
$ cat biryani.md
# Chicken Biryani

- 500 g basmati rice
- 750 g chicken
- 2 onions
- 1 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git log --oneline --graph --all --decorate
* ae34f84 (spicy-biryani) Extra spicy biryani
* 83bef08 (HEAD -> main) Add chicken biryani
* da95bc8 Add masala chai
```

```console
$ git switch spicy-biryani
Switched to branch 'spicy-biryani'
```

```console
$ grep chill biryani.md
- 3 tsp chilli powder
- 4 green chillies
```

```console
$ git switch main
Switched to branch 'main'
```

```console
$ git branch -v
* main          83bef08 Add chicken biryani
  spicy-biryani ae34f84 Extra spicy biryani
```

```console
$ git switch -c no-sugar-chai
Switched to a new branch 'no-sugar-chai'
```

```console
$ git switch main
Switched to branch 'main'
```

```console
$ git branch -d no-sugar-chai
Deleted branch no-sugar-chai (was 83bef08).
```

```console
$ git branch
* main
  spicy-biryani
```
