# Episode 17: Code review

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

```console
$ git switch -c faster-dosa
Switched to a new branch 'faster-dosa'
```

Edit `dosa.md` in any text editor so it contains:

```
# Dosa

- 3 cups rice
- 1 cup urad dal
- 1 tsp salt

Soak 2 hours. Grind. Ferment overnight.
```

```console
$ git commit -q -am "Soak dosa rice for less time"
```

```console
$ git push -u origin faster-dosa
branch 'faster-dosa' set up to track 'origin/faster-dosa'.
remote: 
remote: Create a pull request for 'faster-dosa' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/faster-dosa        
remote: 
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 * [new branch]      faster-dosa -> faster-dosa
```

Edit `dosa.md` in any text editor so it contains:

```
# Dosa

- 3 cups rice
- 1 cup urad dal
- 1 tsp salt

Soak 4 hours. Grind. Ferment overnight.
```

```console
$ git commit -q -am "Soak 4 hours, as suggested in review"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   b94792f..d0b6478  faster-dosa -> faster-dosa
```
