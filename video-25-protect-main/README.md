# Episode 25: Protect main: branch protection rules

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

The rule was made on the website: Settings > Branches > Add branch protection rule > Branch name pattern: main > Require a pull request before merging (Require approvals unticked, because one person cannot approve their own pull request) > Require status checks to pass > check.

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 1.5 tsp sugar
- 2 pinches cardamom
- 1 small piece ginger

Boil water, add tea, milk, sugar. Simmer 4 minutes. Serve hot with biscuits.
```

```console
$ git commit -q -am "Serve chai with biscuits"
```

```console
$ git push
remote: error: GH006: Protected branch update failed for refs/heads/main.        
remote: 
remote: - Changes must be made through a pull request.        
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 ! [remote rejected] main -> main (protected branch hook declined)
error: failed to push some refs to 'https://github.com/naveenbandladata-creator/family-recipe-book.git'
```  (exit code 1)

```console
$ git switch -c chai-biscuits
Switched to a new branch 'chai-biscuits'
```

```console
$ git push -u origin chai-biscuits
branch 'chai-biscuits' set up to track 'origin/chai-biscuits'.
remote: 
remote: Create a pull request for 'chai-biscuits' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/chai-biscuits        
remote: 
To https://github.com/naveenbandladata-creator/family-recipe-book.git
 * [new branch]      chai-biscuits -> chai-biscuits
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls -f title="Serve chai with biscuits" -f head=chai-biscuits -f base=main -f body="Via a pull request, as main is protected." --jq .number
9
```

GitHub Actions run: **Check recipes** (pull_request) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/49000641276

```console
$ git switch -c no-method
Switched to a new branch 'no-method'
```

Edit `halwa.md` in any text editor so it contains:

```
# Halwa

- 1 cup rava
- 1 cup sugar
```

```console
$ git add halwa.md && git commit -q -m "Add halwa" && git push -q -u origin no-method
remote: 
remote: Create a pull request for 'no-method' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/no-method        
remote: 
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls -f title="Add halwa" -f head=no-method -f base=main -f body="Forgot the method." --jq .number
10
```

GitHub Actions run: **Check recipes** (pull_request) -> failure  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/49000665078

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls/10/merge -X PUT -f merge_method=merge
{"message":"At least 1 approving review is required by reviewers with write access.","documentation_url":"https://docs.github.com/articles/about-protected-branches","status":"405"}gh: At least 1 approving review is required by reviewers with write access. (HTTP 405)
```  (exit code 1)

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls/10/merge -X PUT -f merge_method=merge
{"sha":"15d6caefd6346b78a8b838ec973a9d0f34d6de44","merged":true,"message":"Pull Request successfully merged"}
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls/9/merge -X PUT -f merge_method=merge --jq .message
Pull Request successfully merged
```

```console
$ git switch -q main && git pull -q && git log --oneline -3
348a812 Merge pull request #9 from naveenbandladata-creator/chai-biscuits
15d6cae Merge pull request #10 from naveenbandladata-creator/no-method
61a0950 Add halwa
```

```console
$ python3 .github/check_recipes.py
ok    biryani.md
ok    chai.md
ok    dosa.md
FAIL  halwa.md
ok    paneer.md
ok    rasam.md
ok    upma.md
1 recipe(s) need a title, ingredients (- lines) and a method
```  (exit code 1)

```console
$ git switch -c halwa-method
Switched to a new branch 'halwa-method'
```

Edit `halwa.md` in any text editor so it contains:

```
# Halwa

- 1 cup rava
- 1 cup sugar

Roast rava in ghee. Add sugar syrup. Stir until thick.
```

```console
$ git commit -q -am "Add halwa method" && git push -q -u origin halwa-method
remote: 
remote: Create a pull request for 'halwa-method' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/halwa-method        
remote: 
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls -f title="Add halwa method" -f head=halwa-method -f base=main -f body="Fixes the check on main." --jq .number
11
```

GitHub Actions run: **Check recipes** (pull_request) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/49001013634

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls/11/merge -X PUT -f merge_method=merge --jq .message
Pull Request successfully merged
```

```console
$ git switch -q main && git pull -q && python3 .github/check_recipes.py
ok    biryani.md
ok    chai.md
ok    dosa.md
ok    halwa.md
ok    paneer.md
ok    rasam.md
ok    upma.md
```

```console
$ git switch -c add-kheer
Switched to a new branch 'add-kheer'
```

Edit `kheer.md` in any text editor so it contains:

```
# Kheer

- 1 litre milk
- 1/4 cup rice
- 1/2 cup sugar
```

```console
$ git add kheer.md && git commit -q -m "Add kheer" && git push -q -u origin add-kheer
remote: 
remote: Create a pull request for 'add-kheer' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/add-kheer        
remote: 
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls -f title="Add kheer" -f head=add-kheer -f base=main -f body="Forgot the method again." --jq .number
12
```

GitHub Actions run: **Check recipes** (pull_request) -> failure  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/49001178291

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/pulls/12/merge -X PUT -f merge_method=merge
{"message":"Required status check \"check\" is failing.","documentation_url":"https://docs.github.com/articles/about-protected-branches","status":"405"}gh: Required status check "check" is failing. (HTTP 405)
```  (exit code 1)

