# Episode 14: Two computers: clone, fetch, pull

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

```console
$ git clone https://github.com/naveenbandladata-creator/family-recipe-book.git office-book
Cloning into 'office-book'...
```

```console
$ ls
biryani.md
chai.md
dosa.md
```

```console
$ git log --oneline
1e6da43 Add .gitignore
fa6d3b4 Add dosa
3776e22 More cardamom, add ginger
300a2f6 Add chicken biryani
1f1d3be Add masala chai
```

Edit `paneer.md` in any text editor so it contains:

```
# Paneer Butter Masala

- 250 g paneer
- 2 tomatoes
- 2 tbsp butter
- 1/4 cup cream

Cook tomato gravy. Add butter, cream, paneer.
```

```console
$ git add paneer.md && git commit -q -m "Add paneer butter masala"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   1e6da43..20266ca  main -> main
```

```console
$ ls
biryani.md
chai.md
dosa.md
```

```console
$ git fetch
From https://github.com/naveenbandladata-creator/family-recipe-book
   1e6da43..20266ca  main       -> origin/main
```

```console
$ git status
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

```console
$ ls
biryani.md
chai.md
dosa.md
```

```console
$ git log --oneline main..origin/main
20266ca Add paneer butter masala
```

```console
$ git pull
Updating 1e6da43..20266ca
Fast-forward
 paneer.md | 8 ++++++++
 1 file changed, 8 insertions(+)
 create mode 100644 paneer.md
```

```console
$ ls
biryani.md
chai.md
dosa.md
paneer.md
```
