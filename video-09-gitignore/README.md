# Episode 9: .gitignore: the never-save list

Every command from the video, with the real output we got (git 2.43.0, Linux).
Your IDs (like `3917c8f`) and dates will be different. That is normal: every save point gets its own ID.

Commands run in order, in one terminal. Where a step says "Edit", open the file in any text editor.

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

Edit `.env` in any text editor so it contains:

```
SHOP_PASSWORD=mango123
```

```console
$ head -c 60000000 /dev/urandom > photos.zip && mkdir -p tmp && echo draft > tmp/notes.txt
```

```console
$ ls -la
total 58624
drwxr-xr-x 4 root root     4096 Dec 12 08:20 .
drwxr-xr-x 3 root root     4096 Dec 12 08:20 ..
-rw-r--r-- 1 root root       23 Dec 12 08:20 .env
drwxr-xr-x 8 root root     4096 Dec 12 08:20 .git
-rw-r--r-- 1 root root      163 Dec 12 08:20 biryani.md
-rw-r--r-- 1 root root      147 Dec 12 08:20 chai.md
-rw-r--r-- 1 root root 60000000 Dec 12 08:20 photos.zip
drwxr-xr-x 2 root root     4096 Dec 12 08:20 tmp
```

```console
$ git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.env
	photos.zip
	tmp/

nothing added to commit but untracked files present (use "git add" to track)
```

Edit `.gitignore` in any text editor so it contains:

```
# never pack these
.env
*.zip
tmp/
```

```console
$ git status
On branch main
Untracked files:
  (use "git add <file>..." to include in what will be committed)
	.gitignore

nothing added to commit but untracked files present (use "git add" to track)
```

```console
$ git check-ignore -v .env photos.zip tmp/notes.txt
.gitignore:2:.env	.env
.gitignore:3:*.zip	photos.zip
.gitignore:4:tmp/	tmp/notes.txt
```

```console
$ git add .gitignore && git commit -q -m "Add .gitignore"
```

```console
$ git add .env
The following paths are ignored by one of your .gitignore files:
.env
hint: Use -f if you really want to add them.
hint: Turn this message off by running
hint: "git config advice.addIgnoredFile false"
```  (exit code 1)

Edit `secret.txt` in any text editor so it contains:

```
card PIN 4321
```

```console
$ git add secret.txt && git commit -q -m "oops, secret"
```

Edit `.gitignore` in any text editor so it contains:

```
# never pack these
.env
*.zip
tmp/
secret.txt
```

Edit `secret.txt` in any text editor so it contains:

```
card PIN 9999
```

```console
$ git status --short
 M .gitignore
 M secret.txt
```

```console
$ git rm --cached secret.txt
rm 'secret.txt'
```

```console
$ git commit -q -am "Stop tracking secret.txt"
```

```console
$ git status --short
```

```console
$ ls secret.txt
secret.txt
```

```console
$ git log --oneline
40dd444 Stop tracking secret.txt
629cba9 oops, secret
587be5e Add .gitignore
5eb5c9e Add chicken biryani
e43348d Add masala chai
```

```console
$ git show HEAD~1:secret.txt
card PIN 4321
```
