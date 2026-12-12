# Episode 29: Errors clinic 3: broken robots and blocked merges

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.


```console
$ git switch -q main && git pull -q && git switch -c broken-robot
Switched to a new branch 'broken-robot'
```

Edit `.github/workflows/broken.yml` in any text editor so it contains:

```
name: Broken robot
on: push
jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - name: Say hello
         run: echo "hello"
```

```console
$ git add .github && git commit -q -m "Add a broken robot" && git push -q -u origin broken-robot
remote: 
remote: Create a pull request for 'broken-robot' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/family-recipe-book/pull/new/broken-robot        
remote: 
```

GitHub Actions run: **Shop order** (push) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48997233065

GitHub Actions run: **Hello robot** (push) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48997233093

GitHub Actions run: **.github/workflows/broken.yml** (push) -> failure  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48997231718

Edit `.github/workflow/robot.yml` in any text editor so it contains:

```
name: Lost robot
on: push
jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - name: Say hello
        run: echo "Hello from GitHub Actions"
      - name: Count recipes
        run: ls *.md | grep -v README | wc -l
```

```console
$ git add .github && git commit -q -m "Robot in the wrong folder" && git push -q
```

GitHub Actions run: **Hello robot** (push) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48997270703

GitHub Actions run: **Shop order** (push) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48997270699

```console
$ ls .github
check_recipes.py
workflow
workflows
```

