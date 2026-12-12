# Episode 5: Look back: log, diff, show, blame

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

```console
$ git log
commit 6c670be3ba9828804c84ca683b87ec9f4555fad6
Author: Naveen <naveen@example.com>
Date:   Sat Dec 12 08:34:04 2026 +0000

    More cardamom, add ginger

commit 3917c8f11c13cad51fc465deb538d7da7f6a6b2d
Author: Naveen <naveen@example.com>
Date:   Sat Dec 12 08:34:04 2026 +0000

    Add chicken biryani

commit eef600d33cf54f32e1482dfb8a1db82e12f19fb9
Author: Naveen <naveen@example.com>
Date:   Sat Dec 12 08:34:04 2026 +0000

    Add masala chai
```

```console
$ git log --oneline
6c670be More cardamom, add ginger
3917c8f Add chicken biryani
eef600d Add masala chai
```

Edit `biryani.md` in any text editor so it contains:

```
# Chicken Biryani

- 500 g basmati rice
- 750 g chicken
- 2 onions
- 2 tsp chilli powder
- 1 cup yogurt

Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git diff
diff --git a/biryani.md b/biryani.md
index d5ba320..ce04d36 100644
--- a/biryani.md
+++ b/biryani.md
@@ -3,7 +3,7 @@
 - 500 g basmati rice
 - 750 g chicken
 - 2 onions
-- 1 tsp chilli powder
+- 2 tsp chilli powder
 - 1 cup yogurt
 
 Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git add biryani.md
```

```console
$ git diff
```

```console
$ git diff --staged
diff --git a/biryani.md b/biryani.md
index d5ba320..ce04d36 100644
--- a/biryani.md
+++ b/biryani.md
@@ -3,7 +3,7 @@
 - 500 g basmati rice
 - 750 g chicken
 - 2 onions
-- 1 tsp chilli powder
+- 2 tsp chilli powder
 - 1 cup yogurt
 
 Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```

```console
$ git -c user.name="Mom" -c user.email="mom@example.com" commit -q -m "Spicier biryani"
```

```console
$ git log --oneline
5105f2f Spicier biryani
6c670be More cardamom, add ginger
3917c8f Add chicken biryani
eef600d Add masala chai
```

```console
$ git show HEAD~1 --stat
commit 6c670be3ba9828804c84ca683b87ec9f4555fad6
Author: Naveen <naveen@example.com>
Date:   Sat Dec 12 08:34:04 2026 +0000

    More cardamom, add ginger

 chai.md | 3 ++-
 1 file changed, 2 insertions(+), 1 deletion(-)
```

```console
$ git show HEAD~1
commit 6c670be3ba9828804c84ca683b87ec9f4555fad6
Author: Naveen <naveen@example.com>
Date:   Sat Dec 12 08:34:04 2026 +0000

    More cardamom, add ginger

diff --git a/chai.md b/chai.md
index ad955dd..e10be57 100644
--- a/chai.md
+++ b/chai.md
@@ -4,6 +4,7 @@
 - 1 cup milk
 - 2 tsp tea leaves
 - 2 tsp sugar
-- 1 pinch cardamom
+- 2 pinches cardamom
+- 1 small piece ginger
 
 Boil water, add tea, milk, sugar. Simmer 3 minutes.
```

```console
$ git log --oneline -- chai.md
6c670be More cardamom, add ginger
eef600d Add masala chai
```

```console
$ git blame biryani.md
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 1) # Chicken Biryani
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 2) 
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 3) - 500 g basmati rice
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 4) - 750 g chicken
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 5) - 2 onions
5105f2f1 (Mom    2026-12-12 08:34:04 +0000 6) - 2 tsp chilli powder
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 7) - 1 cup yogurt
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 8) 
3917c8f1 (Naveen 2026-12-12 08:34:04 +0000 9) Cook rice 70%. Layer with chicken masala. Dum 25 minutes.
```
