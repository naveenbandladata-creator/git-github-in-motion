"""Real Git runs for Git & GitHub in Motion, Phase 1.

Every command shown on screen in gh01..gh10 is run here, in a clean HOME, and its real output
(stdout + stderr, exit code) is saved to lab/transcripts/ghNN.json. Episodes only display these files.
    python3 lab/lab.py            # re-runs everything from scratch
"""
import json, os, shutil, subprocess, sys

ROOT = '/tmp/ghlab'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'transcripts')
ENV = dict(PATH='/usr/local/bin:/usr/bin:/bin', HOME=f'{ROOT}/home', LANG='C.UTF-8', TERM='dumb',
           COLUMNS='80', GIT_PAGER='cat', PAGER='cat', EDITOR='true', USER='naveen')

class Lab:
    def __init__(self, name, fresh_home=True, cwd='~'):
        self.name, self.steps = name, []
        if fresh_home:
            shutil.rmtree(ENV['HOME'], ignore_errors=True)
            os.makedirs(ENV['HOME'])
        self.cwd = os.path.expanduser(cwd.replace('~', ENV['HOME']))

    def show_cwd(self):
        return self.cwd.replace(ENV['HOME'], '~')

    def run(self, cmd, tag=None):
        if cmd.startswith('cd '):
            tgt = cmd[3:].strip().replace('~', ENV['HOME'])
            self.cwd = os.path.normpath(os.path.join(self.cwd, tgt))
            self.steps.append(dict(cwd=self.show_cwd(), cmd=cmd, out='', code=0, tag=tag))
            return ''
        cwd = self.show_cwd()
        r = subprocess.run(['bash', '-c', cmd], cwd=self.cwd, env=ENV, capture_output=True, text=True)
        out = (r.stdout + r.stderr).replace(ENV['HOME'], '/home/naveen').rstrip('\n')
        self.steps.append(dict(cwd=cwd, cmd=cmd, out=out, code=r.returncode, tag=tag))
        print(f'[{self.name}] {cwd}$ {cmd}\n{out}\n  (exit {r.returncode})')
        return out

    def edit(self, path, content, tag=None):
        """A file edited in a text editor (shown as an editor window, not a command)."""
        full = os.path.join(self.cwd, path)
        os.makedirs(os.path.dirname(full), exist_ok=True)
        with open(full, 'w') as f: f.write(content)
        self.steps.append(dict(cwd=self.show_cwd(), edit=path, content=content, tag=tag))
        print(f'[{self.name}] EDIT {path}:\n{content}')

    def save(self):
        os.makedirs(OUT, exist_ok=True)
        with open(f'{OUT}/{self.name}.json', 'w') as f: json.dump(self.steps, f, indent=1)

CHAI1 = '# Masala Chai\n\n- 1 cup water\n- 1 cup milk\n- 2 tsp tea leaves\n- 2 tsp sugar\n- 1 pinch cardamom\n\nBoil water, add tea, milk, sugar. Simmer 3 minutes.\n'
CHAI2 = CHAI1.replace('1 pinch cardamom', '2 pinches cardamom\n- 1 small piece ginger')
BIR1 = '# Chicken Biryani\n\n- 500 g basmati rice\n- 750 g chicken\n- 2 onions\n- 1 tsp chilli powder\n- 1 cup yogurt\n\nCook rice 70%. Layer with chicken masala. Dum 25 minutes.\n'
DOSA = '# Dosa\n\n- 3 cups rice\n- 1 cup urad dal\n- salt\n\nSoak 6 hours. Grind. Ferment overnight.\n'

def setup_identity(l):
    l.run('git config --global user.name "Naveen"')
    l.run('git config --global user.email "naveen@example.com"')
    l.run('git config --global init.defaultBranch main')

def base_book(l, chai=True, biryani=True):
    l.run('mkdir recipe-book && cd recipe-book && git init -q')
    l.cwd += '/recipe-book'
    if chai:
        l.edit('chai.md', CHAI1); l.run('git add chai.md && git commit -q -m "Add masala chai"')
    if biryani:
        l.edit('biryani.md', BIR1); l.run('git add biryani.md && git commit -q -m "Add chicken biryani"')

# ------------------------------------------------------------------ gh01: why
def gh01():
    l = Lab('gh01')
    l.run('mkdir recipes-the-old-way && cd recipes-the-old-way && touch biryani.docx biryani_v2.docx biryani_final.docx '
          'biryani_final_v2.docx "biryani_final_REAL.docx" "biryani_moms_edits.docx" "biryani_final_REAL_v3 (1).docx"')
    l.run('cd recipes-the-old-way')
    l.run('ls -1')
    l.run('ls -1 | wc -l')
    l.run('cd ~')
    setup_identity(l)
    base_book(l)
    l.edit('chai.md', CHAI2); l.run('git commit -q -am "More cardamom, add ginger"')
    l.edit('dosa.md', DOSA); l.run('git add dosa.md && git commit -q -m "Add dosa"')
    l.run('git log --oneline', tag='log')
    l.run('ls -1', tag='ls')
    l.save()

# ------------------------------------------------------------------ gh02: install + setup
def gh02():
    l = Lab('gh02')
    l.run('git --version', tag='version')
    l.run('git config --global --list', tag='empty_list')
    l.run('mkdir test && cd test && git init -q && echo hi > note.txt && git add note.txt')
    l.cwd += '/test'
    l.run('git commit -m "First save"', tag='no_identity')
    l.run('cd ~')
    l.run('git config --global user.name "Naveen"', tag='name')
    l.run('git config --global user.email "naveen@example.com"', tag='email')
    l.run('git config --global init.defaultBranch main', tag='branch')
    l.run('git config --global --list', tag='list')
    l.run('git config user.name', tag='get_name')
    l.run('cat ~/.gitconfig', tag='file')
    l.run('cd test')
    l.run('git commit -m "First save"', tag='works')
    l.save()

# ------------------------------------------------------------------ gh03: init + status
def gh03():
    l = Lab('gh03')
    setup_identity(l)
    l.run('mkdir recipe-book', tag='mkdir')
    l.run('cd recipe-book', tag='cd')
    l.run('git status', tag='not_repo')
    l.run('git init', tag='init')
    l.run('ls -a', tag='ls_a')
    l.run('ls .git', tag='ls_git')
    l.run('git status', tag='status_empty')
    l.edit('chai.md', CHAI1, tag='edit_chai')
    l.run('git status', tag='status_untracked')
    l.run('git status --short', tag='short')
    l.save()

# ------------------------------------------------------------------ gh04: add + commit
def gh04():
    l = Lab('gh04')
    setup_identity(l)
    l.run('mkdir recipe-book && cd recipe-book && git init -q'); l.cwd += '/recipe-book'
    l.edit('chai.md', CHAI1)
    l.run('git commit -m "Add masala chai"', tag='commit_unstaged')
    l.run('git add chai.md', tag='add')
    l.run('git status', tag='staged')
    l.run('git commit -m "Add masala chai"', tag='commit1')
    l.run('git status', tag='clean')
    l.edit('chai.md', CHAI2, tag='edit2')
    l.run('git status', tag='modified')
    l.run('git add chai.md', tag='add2')
    l.run('git commit -m "More cardamom, add ginger"', tag='commit2')
    l.edit('biryani.md', BIR1, tag='edit_bir')
    l.run('git add .', tag='add_all')
    l.run('git commit -m "Add chicken biryani"', tag='commit3')
    l.run('git commit -m "nothing changed"', tag='nothing')
    l.run('git log --oneline', tag='log')
    l.save()

# ------------------------------------------------------------------ gh05: history
def gh05():
    l = Lab('gh05')
    setup_identity(l)
    base_book(l)
    l.edit('chai.md', CHAI2); l.run('git commit -q -am "More cardamom, add ginger"')
    l.run('git log', tag='log')
    l.run('git log --oneline', tag='oneline')
    l.edit('biryani.md', BIR1.replace('1 tsp chilli powder', '2 tsp chilli powder'), tag='edit')
    l.run('git diff', tag='diff')
    l.run('git add biryani.md', tag='add')
    l.run('git diff', tag='diff_empty')
    l.run('git diff --staged', tag='diff_staged')
    l.run('git -c user.name="Mom" -c user.email="mom@example.com" commit -q -m "Spicier biryani"', tag='commit')
    l.run('git log --oneline', tag='oneline2')
    l.run('git show HEAD~1 --stat', tag='show_stat')
    l.run('git show HEAD~1', tag='show')
    l.run('git log --oneline -- chai.md', tag='file_log')
    l.run('git blame biryani.md', tag='blame')
    l.save()

# ------------------------------------------------------------------ gh06: undo
def gh06():
    l = Lab('gh06')
    setup_identity(l)
    base_book(l)
    # 1. undo an edit not yet added
    l.edit('chai.md', CHAI1.replace('2 tsp sugar', '10 tsp sugar'), tag='bad_edit')
    l.run('git status --short', tag='s1')
    l.run('git restore chai.md', tag='restore')
    l.run('git status --short', tag='s2')
    l.run('grep sugar chai.md', tag='sugar')
    # 2. un-add (unstage)
    l.edit('chai.md', CHAI1.replace('2 tsp sugar', '10 tsp sugar'))
    l.run('git add chai.md', tag='add_bad')
    l.run('git status --short', tag='s3')
    l.run('git restore --staged chai.md', tag='unstage')
    l.run('git status --short', tag='s4')
    l.run('git restore chai.md')
    # 3. fix the last commit message
    l.edit('dosa.md', DOSA); l.run('git add dosa.md')
    l.run('git commit -q -m "Add dsoa"', tag='typo')
    l.run('git log --oneline -1', tag='typo_log')
    l.run('git commit --amend -m "Add dosa"', tag='amend')
    l.run('git log --oneline', tag='amend_log')
    # 4. undo a commit that is already saved: revert
    l.edit('biryani.md', BIR1.replace('750 g chicken', '750 g paneer')); l.run('git commit -q -am "Make biryani with paneer"')
    l.run('git log --oneline', tag='before_revert')
    l.run('git revert --no-edit HEAD', tag='revert')
    l.run('git log --oneline', tag='after_revert')
    l.run('grep chicken biryani.md', tag='chicken_back')
    # 5. what NOT to do: reset --hard throws away unsaved work
    l.edit('chai.md', CHAI2, tag='unsaved_work')
    l.run('git status --short', tag='s5')
    l.run('git reset --hard', tag='reset_hard')
    l.run('grep ginger chai.md', tag='ginger_gone')
    l.save()

# ------------------------------------------------------------------ gh07: branches
def gh07():
    l = Lab('gh07')
    setup_identity(l)
    base_book(l)
    l.run('git branch', tag='branch')
    l.run('git switch -c spicy-biryani', tag='switch_c')
    l.run('git branch', tag='branch2')
    l.edit('biryani.md', BIR1.replace('1 tsp chilli powder', '3 tsp chilli powder\n- 4 green chillies'), tag='edit')
    l.run('git commit -q -am "Extra spicy biryani"', tag='commit')
    l.run('grep -c chill biryani.md', tag='count_branch')
    l.run('git switch main', tag='switch_main')
    l.run('grep -c chill biryani.md', tag='count_main')
    l.run('cat biryani.md', tag='cat_main')
    l.run('git log --oneline --graph --all --decorate', tag='graph')
    l.run('git switch spicy-biryani', tag='switch_back')
    l.run('grep chill biryani.md', tag='grep_branch')
    l.run('git switch main')
    l.run('git branch -v', tag='branch_v')
    l.run('git switch -c no-sugar-chai', tag='second')
    l.run('git switch main')
    l.run('git branch -d no-sugar-chai', tag='delete')
    l.run('git branch', tag='branch3')
    l.save()

# ------------------------------------------------------------------ gh08: merge + conflict
def gh08():
    l = Lab('gh08')
    setup_identity(l)
    base_book(l)
    # fast-forward merge
    l.run('git switch -q -c add-dosa')
    l.edit('dosa.md', DOSA); l.run('git add dosa.md && git commit -q -m "Add dosa"')
    l.run('git switch -q main')
    l.run('git log --oneline --graph --all --decorate', tag='ff_before')
    l.run('git merge add-dosa', tag='ff_merge')
    l.run('git log --oneline --graph --all --decorate', tag='ff_after')
    l.run('git branch -d add-dosa', tag='ff_delete')
    # both changed the SAME line: conflict
    l.run('git switch -c my-chai', tag='my_branch')
    l.edit('chai.md', CHAI1.replace('2 tsp sugar', '1 tsp sugar'), tag='my_edit')
    l.run('git commit -q -am "Less sugar (me)"', tag='my_commit')
    l.run('git switch main', tag='back_main')
    l.edit('chai.md', CHAI1.replace('2 tsp sugar', '3 tsp sugar'), tag='mom_edit')
    l.run('git commit -q -am "More sugar (Mom)"', tag='mom_commit')
    l.run('git log --oneline --graph --all --decorate', tag='diverged')
    l.run('git merge my-chai', tag='conflict')
    l.run('git status', tag='conflict_status')
    l.run('cat chai.md', tag='markers')
    l.edit('chai.md', CHAI1.replace('2 tsp sugar', '2 tsp sugar (1 tsp for Naveen)'), tag='resolve')
    l.run('git add chai.md', tag='add')
    l.run('git commit -m "Merge my-chai: sugar for everyone"', tag='merge_commit')
    l.run('git log --oneline --graph --all --decorate', tag='final_graph')
    # different lines: no conflict
    l.run('git switch -q -c more-rice')
    l.edit('biryani.md', BIR1.replace('500 g basmati rice', '600 g basmati rice')); l.run('git commit -q -am "More rice"')
    l.run('git switch -q main')
    l.edit('biryani.md', BIR1.replace('Dum 25 minutes', 'Dum 30 minutes')); l.run('git commit -q -am "Longer dum"')
    l.run('git merge -m "Merge more-rice" more-rice', tag='auto_merge')
    l.run('grep -E "rice|Dum" biryani.md', tag='both_kept')
    l.save()

# ------------------------------------------------------------------ gh09: .gitignore
def gh09():
    l = Lab('gh09')
    setup_identity(l)
    base_book(l)
    l.edit('.env', 'SHOP_PASSWORD=mango123\n', tag='env')
    l.run('head -c 60000000 /dev/urandom > photos.zip && mkdir -p tmp && echo draft > tmp/notes.txt', tag='junk')
    l.run('ls -la', tag='ls')
    l.run('git status', tag='status_dirty')
    l.edit('.gitignore', '# never pack these\n.env\n*.zip\ntmp/\n', tag='gitignore')
    l.run('git status', tag='status_clean')
    l.run('git check-ignore -v .env photos.zip tmp/notes.txt', tag='check')
    l.run('git add .gitignore && git commit -q -m "Add .gitignore"', tag='commit')
    l.run('git add .env', tag='add_env')
    # the trap: a file committed BEFORE .gitignore stays tracked
    l.edit('secret.txt', 'card PIN 4321\n')
    l.run('git add secret.txt && git commit -q -m "oops, secret"', tag='oops')
    l.edit('.gitignore', '# never pack these\n.env\n*.zip\ntmp/\nsecret.txt\n', tag='gitignore2')
    l.edit('secret.txt', 'card PIN 9999\n')
    l.run('git status --short', tag='still_tracked')
    l.run('git rm --cached secret.txt', tag='rm_cached')
    l.run('git commit -q -am "Stop tracking secret.txt"', tag='commit2')
    l.run('git status --short', tag='after')
    l.run('ls secret.txt', tag='still_on_disk')
    l.run('git log --oneline', tag='log')
    l.run('git show HEAD~1:secret.txt', tag='history')
    l.save()

# ------------------------------------------------------------------ gh10: errors clinic
def gh10():
    l = Lab('gh10')
    l.run('git config --global init.defaultBranch main')
    # 1. not a git repository
    l.run('mkdir recipe-book && cd recipe-book')
    l.cwd += '/recipe-book'
    l.run('git status', tag='e_not_repo')
    l.run('git init -q')
    # 2. identity unknown
    l.edit('chai.md', CHAI1); l.run('git add chai.md')
    l.run('git commit -m "Add masala chai"', tag='e_identity')
    l.run('git config --global user.name "Naveen"')
    l.run('git config --global user.email "naveen@example.com"')
    l.run('git commit -q -m "Add masala chai"')
    # 3. typo in file name
    l.run('git add chia.md', tag='e_pathspec')
    # 4. nothing to commit
    l.run('git commit -m "save again"', tag='e_nothing')
    # 5. forgot to add
    l.edit('biryani.md', BIR1)
    l.run('git commit -m "Add biryani"', tag='e_untracked')
    l.run('git add biryani.md && git commit -q -m "Add chicken biryani"')
    # 6. branch name typo
    l.run('git switch spicy', tag='e_no_branch')
    # 7. switching with unsaved changes that would be lost
    l.run('git switch -q -c spicy && sed -i "s/1 tsp chilli/3 tsp chilli/" biryani.md && git commit -q -am "spicy" && git switch -q main')
    l.run('sed -i "s/1 tsp chilli/2 tsp chilli/" biryani.md')
    l.run('git switch spicy', tag='e_overwritten')
    l.run('git stash', tag='stash')
    l.run('git switch spicy', tag='switch_ok')
    l.run('git switch -q main && git stash pop', tag='stash_pop')
    l.run('git commit -q -am "medium spicy"')
    # 8. merge conflict, then trying to switch away
    l.run('git merge spicy', tag='e_conflict')
    l.run('git switch spicy', tag='e_resolve_first')
    l.run('git merge --abort', tag='abort')
    l.run('git status --short', tag='abort_status')
    # 9. detached HEAD
    l.run('git log --oneline', tag='log')
    first = l.steps[-1]['out'].splitlines()[-1].split()[0]
    l.run(f'git switch {first}', tag='e_branch_expected')
    l.run(f'git checkout {first}', tag='e_detached')
    l.run('git switch main', tag='back')
    # 10. deleting a branch that is not merged
    l.run('git branch -d spicy', tag='e_not_merged')
    l.save()

if __name__ == '__main__':
    shutil.rmtree(ROOT, ignore_errors=True); os.makedirs(ROOT)
    for fn in [gh01, gh02, gh03, gh04, gh05, gh06, gh07, gh08, gh09, gh10]:
        fn()
