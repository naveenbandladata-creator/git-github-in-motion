# Episode 2: Install Git and tell it who you are

Every command from the video, with the real output we got (git 2.43.0, Linux).
Your IDs (like `3917c8f`) and dates will be different. That is normal: every save point gets its own ID.

Commands run in order, in one terminal. Where a step says "Edit", open the file in any text editor.

```console
$ git --version
git version 2.43.0
```

```console
$ git config --global --list
fatal: unable to read config file '/home/naveen/.gitconfig': No such file or directory
```  (exit code 128)

```console
$ mkdir test && cd test && git init -q && echo hi > note.txt && git add note.txt
```

```console
$ git commit -m "First save"
Author identity unknown

*** Please tell me who you are.

Run

  git config --global user.email "you@example.com"
  git config --global user.name "Your Name"

to set your account's default identity.
Omit --global to set the identity only in this repository.

fatal: unable to auto-detect email address (got 'root@vm.(none)')
```  (exit code 128)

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
$ git config --global --list
user.name=Naveen
user.email=naveen@example.com
init.defaultbranch=main
```

```console
$ git config user.name
Naveen
```

```console
$ cat ~/.gitconfig
[user]
	name = Naveen
	email = naveen@example.com
[init]
	defaultBranch = main
```

```console
$ cd test
```

```console
$ git commit -m "First save"
[master (root-commit) fd48624] First save
 1 file changed, 1 insertion(+)
 create mode 100644 note.txt
```
