# Episode 1: Why you need Git

Every command from the video, with the real output we got (git 2.43.0, Linux).
Your IDs (like `3917c8f`) and dates will be different. That is normal: every save point gets its own ID.

Commands run in order, in one terminal. Where a step says "Edit", open the file in any text editor.

```console
$ mkdir recipes-the-old-way && cd recipes-the-old-way && touch biryani.docx biryani_v2.docx biryani_final.docx biryani_final_v2.docx "biryani_final_REAL.docx" "biryani_moms_edits.docx" "biryani_final_REAL_v3 (1).docx"
```

```console
$ cd recipes-the-old-way
```

```console
$ ls -1
biryani.docx
biryani_final.docx
biryani_final_REAL.docx
biryani_final_REAL_v3 (1).docx
biryani_final_v2.docx
biryani_moms_edits.docx
biryani_v2.docx
```

```console
$ ls -1 | wc -l
7
```

```console
$ cd ~
```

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

```console
$ git commit -q -am "More cardamom, add ginger"
```

Edit `dosa.md` in any text editor so it contains:

```
# Dosa

- 3 cups rice
- 1 cup urad dal
- salt

Soak 6 hours. Grind. Ferment overnight.
```

```console
$ git add dosa.md && git commit -q -m "Add dosa"
```

```console
$ git log --oneline
a4196a9 Add dosa
51a545d More cardamom, add ginger
83bef08 Add chicken biryani
da95bc8 Add masala chai
```

```console
$ ls -1
biryani.md
chai.md
dosa.md
```
