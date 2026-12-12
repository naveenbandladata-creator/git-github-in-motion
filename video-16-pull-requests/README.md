# Episode 16: Pull requests

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

```console
$ git switch -c add-rasam
Switched to a new branch 'add-rasam'
```

Edit `rasam.md` in any text editor so it contains:

```
# Rasam

- 2 tomatoes
- 1 tsp rasam powder
- 1 tsp tamarind paste
- 1 tsp pepper

Boil tomatoes with tamarind. Add powder. Temper with mustard.
```

```console
$ git add rasam.md && git commit -q -m "Add Amma's rasam (closes #3)"
```

```console
$ git push -u origin add-rasam
branch 'add-rasam' set up to track 'origin/add-rasam'.
remote: 
remote: Create a pull request for 'add-rasam' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/add-rasam        
remote: 
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 * [new branch]      add-rasam -> add-rasam
```

```console
$ git switch main
Your branch is up to date with 'origin/main'.
Switched to branch 'main'
```

```console
$ git pull
Updating eac3b51..a14aa79
Fast-forward
 rasam.md | 8 ++++++++
 1 file changed, 8 insertions(+)
 create mode 100644 rasam.md
From https://github.com/naveenbandladata-creator/family-recipe-book
   eac3b51..a14aa79  main       -> origin/main
```

```console
$ git push origin --delete add-rasam
error: RPC failed; HTTP 403 curl 22 The requested URL returned error: 403
send-pack: unexpected disconnect while reading sideband packet
fatal: the remote end hung up unexpectedly
Everything up-to-date
```  (exit code 1)

```console
$ git branch -d add-rasam
Deleted branch add-rasam (was a1f4eb3).
```

```console
$ git log --oneline --graph -4
*   a14aa79 Merge pull request #4 from naveenbandladata-creator/add-rasam
|\  
| * a1f4eb3 Add Amma's rasam (closes #3)
|/  
* eac3b51 Add salt amount to dosa (fixes #2)
* fb8ecf0 Less sugar in chai (fixes #1)
```
