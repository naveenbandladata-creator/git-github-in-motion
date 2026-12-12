# Episode 27: Labels, milestones and Projects

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

Labels and the milestone were made with GitHub's REST API (gh api). Projects boards are explained in the video, not filmed.

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/labels --jq ".[].name"
accessibility
bug
documentation
duplicate
enhancement
good first issue
help wanted
invalid
question
wontfix
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/labels -f name=festival -f color=f9a825 -f description="Recipes for festivals" --jq .name
festival
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/milestones -f title="Diwali menu" -f description="Sweets and snacks before Diwali" --jq .number
1
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/issues -f title="Add gulab jamun" -f body="For the Diwali menu." -f "labels[]=festival" -F milestone=1 --jq .number
7
```

```console
$ gh api repos/naveenbandladata-creator/family-recipe-book/issues -f title="Add mysore pak" -f body="Also for Diwali." -f "labels[]=festival" -F milestone=1 --jq .number
8
```

