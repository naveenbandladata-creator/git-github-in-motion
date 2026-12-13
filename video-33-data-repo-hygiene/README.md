# Episode 33: Data-repo hygiene: big files, Git LFS, notebooks

Real commands and outputs against https://github.com/naveenbandladata-creator/airflow-in-motion (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

nbstripout: pip install nbstripout. Git LFS: https://git-lfs.com. GitHub blocks files over 100 MB (GH001).

```console
$ git switch -c feature/ball-data
Switched to a new branch 'feature/ball-data'
```

```console
$ ls -lh team-project/all_balls.csv
-rw-r--r-- 1 root root 121M Dec 13 01:39 team-project/all_balls.csv
```

```console
$ git add team-project/all_balls.csv && git commit -m "Add all IPL balls as CSV"
[feature/ball-data 41b7e08] Add all IPL balls as CSV
 1 file changed, 1723687 insertions(+)
 create mode 100644 team-project/all_balls.csv
```

```console
$ git push -u origin feature/ball-data
remote: error: Trace: a156c03388c2c2ac4a2c9d7daab4e986d0c87aa98a02b06943d529d2555a9aa7        
remote: error: See https://gh.io/lfs for more information.        
remote: error: File team-project/all_balls.csv is 120.00 MB; this exceeds GitHub's file size limit of 100.00 MB        
remote: error: GH001: Large files detected. You may want to try Git Large File Storage - https://git-lfs.github.com.        
remote: pre-receive hook declined
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 ! [remote rejected] feature/ball-data -> feature/ball-data (pre-receive hook declined)
error: failed to push some refs to 'https://github.com/naveenbandladata-creator/airflow-in-motion.git'
```  (exit code 1)

```console
$ git reset --soft HEAD~1
```

```console
$ git restore --staged team-project/all_balls.csv
```

Edit `.gitignore` in any text editor so it contains:

```
# data files stay out of Git
team-project/*.csv
.env
```

```console
$ git status --short
 M .gitignore
```

```console
$ git lfs install
Updated Git hooks.
Git LFS initialized.
```

```console
$ git lfs track "*.parquet"
Tracking "*.parquet"
```

```console
$ cat .gitattributes
*.parquet filter=lfs diff=lfs merge=lfs -text
```

```console
$ ls -lh team-project/season_2026.parquet
-rw-r--r-- 1 root root 15M Dec 13 01:39 team-project/season_2026.parquet
```

```console
$ git add .gitignore .gitattributes team-project/season_2026.parquet && git commit -m "Track parquet files with Git LFS"
[feature/ball-data 649943b] Track parquet files with Git LFS
 3 files changed, 6 insertions(+), 5 deletions(-)
 create mode 100644 .gitattributes
 create mode 100644 team-project/season_2026.parquet
```

```console
$ git lfs ls-files
7e9c5559ae * team-project/season_2026.parquet
```

```console
$ git push -u origin feature/ball-data
Uploading LFS objects: 100% (1/1), 16 MB | 0 B/s, done.
branch 'feature/ball-data' set up to track 'origin/feature/ball-data'.
remote: 
remote: Create a pull request for 'feature/ball-data' on GitHub by visiting:        
remote:      https://github.com/naveenbandladata-creator/airflow-in-motion/pull/new/feature/ball-data        
remote: 
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
 * [new branch]      feature/ball-data -> feature/ball-data
```

```console
$ git show HEAD:team-project/season_2026.parquet
version https://git-lfs.github.com/spec/v1
oid sha256:7e9c5559ae6e7842df612cf471f710da7163bdc0611330e0639ec1f4e7cd0690
size 15728640
```

Edit `.gitignore` in any text editor so it contains:

```
.env
logs/
plugins/
config/
__pycache__/
*.pyc

# data files stay out of Git
team-project/*.csv
```

```console
$ git commit -q -am "Keep the existing ignore rules"
```

Edit `team-project/explore.ipynb` in any text editor so it contains:

```
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 7,
   "id": "a1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "183754 runs\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "balls = pd.read_csv('all_balls.csv')\n",
    "print(balls.runs_batter.sum(), 'runs')"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
```

```console
$ git add team-project/explore.ipynb && git commit -q -m "Add exploration notebook"
```

Edit `team-project/explore.ipynb` in any text editor so it contains:

```
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "a1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "184002 runs\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "balls = pd.read_csv('all_balls.csv')\n",
    "print(balls.runs_batter.sum(), 'runs')"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
```

```console
$ git diff --stat
 team-project/explore.ipynb | 4 ++--
 1 file changed, 2 insertions(+), 2 deletions(-)
```

```console
$ git diff
diff --git a/team-project/explore.ipynb b/team-project/explore.ipynb
index e6ff297..f4d3734 100644
--- a/team-project/explore.ipynb
+++ b/team-project/explore.ipynb
@@ -2,7 +2,7 @@
  "cells": [
   {
    "cell_type": "code",
-   "execution_count": 7,
+   "execution_count": 12,
    "id": "a1",
    "metadata": {},
    "outputs": [
@@ -10,7 +10,7 @@
      "name": "stdout",
      "output_type": "stream",
      "text": [
-      "183754 runs\n"
+      "184002 runs\n"
      ]
     }
    ],
```

```console
$ nbstripout --install
```

```console
$ git rm -q --cached team-project/explore.ipynb && git add team-project/explore.ipynb && git commit -q -m "Strip notebook outputs"
```

Edit `team-project/explore.ipynb` in any text editor so it contains:

```
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": 12,
   "id": "a1",
   "metadata": {},
   "outputs": [
    {
     "name": "stdout",
     "output_type": "stream",
     "text": [
      "184002 runs\n"
     ]
    }
   ],
   "source": [
    "import pandas as pd\n",
    "balls = pd.read_csv('all_balls.csv')\n",
    "print(balls.runs_batter.sum(), 'runs')"
   ]
  }
 ],
 "metadata": {
  "kernelspec": {
   "display_name": "Python 3",
   "language": "python",
   "name": "python3"
  }
 },
 "nbformat": 4,
 "nbformat_minor": 5
}
```

```console
$ git status --short
 M team-project/explore.ipynb
```

```console
$ git show HEAD:team-project/explore.ipynb | head -12
{
 "cells": [
  {
   "cell_type": "code",
   "execution_count": null,
   "id": "0",
   "metadata": {},
   "outputs": [],
   "source": [
    "import pandas as pd\n",
    "balls = pd.read_csv('all_balls.csv')\n",
    "print(balls.runs_batter.sum(), 'runs')"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/airflow-in-motion.git
   649943b..0bc6281  feature/ball-data -> feature/ball-data
```

```console
$ git diff --stat
```

```console
$ git status --short
 M team-project/explore.ipynb
```

