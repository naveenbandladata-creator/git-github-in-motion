# Episode 19: README, licence, profile

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Issues and pull requests were created through GitHub's REST API from our cloud computer; on the website you click New issue / Create pull request.

Edit `README.md` in any text editor so it contains:

```
# Family Recipe Book

Our family's recipes, kept with Git. Made for the **Git & GitHub in Motion** series on
[Data In Motion](https://www.youtube.com/@DataInMotionYT).

## Recipes

| Recipe | File |
|---|---|
| Masala chai | [chai.md](chai.md) |
| Chicken biryani | [biryani.md](biryani.md) |
| Dosa | [dosa.md](dosa.md) |
| Paneer butter masala | [paneer.md](paneer.md) |
| Rasam | [rasam.md](rasam.md) |

## Add your family's recipe

1. Fork this repo.
2. Add one file, like `your-recipe.md`.
3. Open a pull request.
```

Edit `LICENSE` in any text editor so it contains:

```
MIT License

Copyright (c) 2026 Naveen Bandla

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
```

```console
$ git add LICENSE && git commit -q -m "Add MIT licence text"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   9832e50..9970c34  main -> main
```

```console
$ git log --oneline -3
9970c34 Add MIT licence text
9832e50 Add README and MIT licence
a14aa79 Merge pull request #4 from naveenbandladata-creator/add-rasam
```

Edit `README.md` in any text editor so it contains:

```
### Hi, I'm Naveen

I make free, animated data engineering lessons on YouTube: **[Data In Motion](https://www.youtube.com/@DataInMotionYT)**.

Every run, number and error on screen is real.

**Series and their code**
- Git & GitHub in Motion: [git-github-in-motion](https://github.com/naveenbandladata-creator/git-github-in-motion)
- Airflow in Motion: [airflow-in-motion](https://github.com/naveenbandladata-creator/airflow-in-motion)
- Spark UI in Motion: [spark-ui-labs](https://github.com/naveenbandladata-creator/spark-ui-labs)
```

```console
$ git add README.md && git commit -q -m "Add profile README" && git push -q -u origin main && git log --oneline
e3c77f3 Add profile README
```
