# Episode 11: Git vs GitHub

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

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

Edit `dosa.md` in any text editor so it contains:

```
# Dosa

- 3 cups rice
- 1 cup urad dal
- salt

Soak 6 hours. Grind. Ferment overnight.
```

Edit `.gitignore` in any text editor so it contains:

```
# never pack these
.env
*.zip
tmp/
```

```console
$ git log --oneline
1e6da43 Add .gitignore
fa6d3b4 Add dosa
3776e22 More cardamom, add ginger
300a2f6 Add chicken biryani
1f1d3be Add masala chai
```

```console
$ git remote -v
```

```console
$ git remote add origin https://github.com/naveenbandladata-creator/family-recipe-book.git
```

```console
$ git remote -v
origin	https://github.com/naveenbandladata-creator/family-recipe-book.git (fetch)
origin	https://github.com/naveenbandladata-creator/family-recipe-book.git (push)
```

```console
$ git push -u origin main
branch 'main' set up to track 'origin/main'.
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 * [new branch]      main -> main
```

```console
$ git status
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

```console
$ git remote add origin https://github.com/naveenbandladata-creator/family-recipe-book.git
error: remote origin already exists.
```  (exit code 3)
