# Episode 15: Issues

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

Edit `dosa.md` in any text editor so it contains:

```
# Dosa

- 3 cups rice
- 1 cup urad dal
- 1 tsp salt

Soak 6 hours. Grind. Ferment overnight.
```

```console
$ git commit -q -am "Add salt amount to dosa (fixes #2)"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   fb8ecf0..eac3b51  main -> main
```
