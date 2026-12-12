"""Real GitHub runs for Git & GitHub in Motion, Phase 2 (episodes gh11..gh20).

Runs against the REAL GitHub repos of naveenbandladata-creator (family-recipe-book, spoon-knife fork, profile repo).
These steps change real repos, so this script is run once, step by step: python3 lab/lab2.py <part>
Transcripts go to lab/transcripts/ghNN.json (same format as lab.py).
"""
import json, os, shutil, subprocess, sys

ROOT = '/tmp/gh2lab'
HOMEDIR = f'{ROOT}/home'
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'transcripts')
ENV = dict(os.environ, HOME=HOMEDIR, LANG='C.UTF-8', TERM='dumb', COLUMNS='80', GIT_PAGER='cat', PAGER='cat',
           EDITOR='true', GH_PAGER='cat', NO_COLOR='1', GH_PROMPT_DISABLED='1')
URL = 'https://github.com/naveenbandladata-creator/family-recipe-book.git'
NAME, EMAIL = 'Naveen', '350774076+naveenbandladata-creator@users.noreply.github.com'

class Lab:
    def __init__(self, name, cwd='~'):
        self.name, self.steps = name, []
        self.cwd = cwd.replace('~', HOMEDIR)
    def show_cwd(self, cwd=None):
        return (cwd or self.cwd).replace(HOMEDIR, '~')
    def run(self, cmd, tag=None, cwd=None, show=True):
        if cmd.startswith('cd '):
            self.cwd = os.path.normpath(os.path.join(self.cwd, cmd[3:].strip().replace('~', HOMEDIR)))
            if show: self.steps.append(dict(cwd=self.show_cwd(), cmd=cmd, out='', code=0, tag=tag))
            return ''
        where = (cwd or self.cwd).replace('~', HOMEDIR)
        r = subprocess.run(['bash', '-c', cmd], cwd=where, env=ENV, capture_output=True, text=True)
        out = (r.stdout + r.stderr).replace(HOMEDIR, '/home/naveen').rstrip('\n')
        if show: self.steps.append(dict(cwd=self.show_cwd(where), cmd=cmd, out=out, code=r.returncode, tag=tag))
        print(f'[{self.name}] {self.show_cwd(where)}$ {cmd}\n{out}\n  (exit {r.returncode})', flush=True)
        return out
    def edit(self, path, content, tag=None, cwd=None):
        where = (cwd or self.cwd).replace('~', HOMEDIR)
        full = os.path.join(where, path); os.makedirs(os.path.dirname(full), exist_ok=True)
        open(full, 'w').write(content)
        self.steps.append(dict(cwd=self.show_cwd(where), edit=path, content=content, tag=tag))
    def save(self):
        os.makedirs(OUT, exist_ok=True)
        json.dump(self.steps, open(f'{OUT}/{self.name}.json', 'w'), indent=1)

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab import CHAI1, CHAI2, BIR1, DOSA
RASAM = '# Rasam\n\n- 2 tomatoes\n- 1 tsp rasam powder\n- 1 tsp tamarind paste\n- 1 tsp pepper\n\nBoil tomatoes with tamarind. Add powder. Temper with mustard.\n'
PANEER = '# Paneer Butter Masala\n\n- 250 g paneer\n- 2 tomatoes\n- 2 tbsp butter\n- 1/4 cup cream\n\nCook tomato gravy. Add butter, cream, paneer.\n'

def identity(l):
    l.run(f'git config --global user.name "{NAME}"', show=False)
    l.run(f'git config --global user.email "{EMAIL}"', show=False)
    l.run('git config --global init.defaultBranch main', show=False)

def setup():
    shutil.rmtree(ROOT, ignore_errors=True); os.makedirs(HOMEDIR)

# ---- gh11 + gh13: the recipe book from Phase 1, then put it on GitHub
def part_push():
    setup()
    l = Lab('gh13')
    identity(l)
    l.run('mkdir recipe-book && cd recipe-book && git init -q', show=False); l.cwd += '/recipe-book'
    l.edit('chai.md', CHAI1); l.run('git add chai.md && git commit -q -m "Add masala chai"', show=False)
    l.edit('biryani.md', BIR1); l.run('git add biryani.md && git commit -q -m "Add chicken biryani"', show=False)
    l.edit('chai.md', CHAI2); l.run('git commit -q -am "More cardamom, add ginger"', show=False)
    l.edit('dosa.md', DOSA); l.run('git add dosa.md && git commit -q -m "Add dosa"', show=False)
    l.edit('.gitignore', '# never pack these\n.env\n*.zip\ntmp/\n'); l.run('git add .gitignore && git commit -q -m "Add .gitignore"', show=False)
    l.run('git log --oneline', tag='log')
    l.run('git remote -v', tag='no_remote')
    l.run(f'git remote add origin {URL}', tag='remote_add')
    l.run('git remote -v', tag='remote_v')
    l.run('git push -u origin main', tag='push')
    l.run('git status', tag='status_up_to_date')
    l.run(f'git remote add origin {URL}', tag='e_remote_exists')
    l.save()

# ---- gh14: two computers
def part_sync():
    l = Lab('gh14')
    l.run(f'git clone {URL} office-book', tag='clone')
    l.run('cd office-book', tag='cd')
    l.run('ls', tag='ls')
    l.run('git log --oneline', tag='log')
    l.edit('paneer.md', PANEER, tag='edit')
    l.run('git add paneer.md && git commit -q -m "Add paneer butter masala"', tag='commit')
    l.run('git push', tag='push')
    l.cwd = HOMEDIR + '/recipe-book'
    l.run('ls', tag='laptop_ls')
    l.run('git fetch', tag='fetch')
    l.run('git status', tag='behind')
    l.run('ls', tag='laptop_ls2')
    l.run('git log --oneline main..origin/main', tag='incoming')
    l.run('git pull', tag='pull')
    l.run('ls', tag='laptop_ls3')
    l.save()

# ---- gh15: issues (created with the REST API: the session blocks GitHub GraphQL, which gh issue/pr commands use;
#      on screen they are shown as the real web pages)
R = 'repos/naveenbandladata-creator/family-recipe-book'
def api(l, args, tag=None):
    return l.run(f'gh api {R}/{args}', tag=tag, show=tag is not None)

def part_issues():
    l = Lab('gh15', cwd='~/recipe-book')
    api(l, 'issues -f title="Chai is too sweet" -f body="Two teaspoons of sugar is too much for most of us. Can we make it one and a half?" --jq .number', 'i1')
    api(l, 'issues -f title="Dosa: how much salt?" -f body="The dosa recipe just says salt. How much?" --jq .number', 'i2')
    api(l, 'issues -f title="Add a rasam recipe" -f body="Amma\'s rasam is missing from the book." --jq .number', 'i3')
    api(l, 'issues/1/comments -f body="Done in fb8ecf0: chai now uses 1.5 tsp sugar." --jq .id', 'c1')
    api(l, 'issues/1 -X PATCH -f state=closed --jq .state', 'close1')
    l.edit('dosa.md', DOSA.replace('- salt', '- 1 tsp salt'), tag='edit')
    l.run('git commit -q -am "Add salt amount to dosa (fixes #2)"', tag='commit')
    l.run('git push', tag='push')
    l.run('sleep 10', show=False)
    api(l, 'issues/2 --jq .state', 'state2')
    l.save()

# ---- gh16: pull request
def part_pr():
    l = Lab('gh16', cwd='~/recipe-book')
    l.run('git switch -c add-rasam', tag='branch')
    l.edit('rasam.md', RASAM, tag='edit')
    l.run('git add rasam.md && git commit -q -m "Add Amma\'s rasam (closes #3)"', tag='commit')
    l.run('git push -u origin add-rasam', tag='push')
    api(l, 'pulls -f title="Add Amma\'s rasam" -f head=add-rasam -f base=main -f body="Adds the rasam recipe. Closes #3." --jq .number', 'pr')
    l.save()

def part_pr_merge():
    l = Lab('gh16b', cwd='~/recipe-book')
    api(l, 'pulls/4/merge -X PUT -f merge_method=merge --jq .message', 'merge')
    l.run('git switch main', tag='switch')
    l.run('git pull', tag='pull')
    l.run('git push origin --delete add-rasam', tag='delete_remote')
    l.run('git branch -d add-rasam', tag='delete_local')
    l.run('git log --oneline --graph -4', tag='graph')
    l.run('sleep 5', show=False)
    api(l, 'issues/3 --jq .state', 'state3')
    l.save()

# ---- gh17: review
def part_review():
    l = Lab('gh17', cwd='~/recipe-book')
    l.run('git switch -c faster-dosa', tag='branch')
    l.edit('dosa.md', DOSA.replace('- salt', '- 1 tsp salt').replace('Soak 6 hours', 'Soak 2 hours'), tag='edit')
    l.run('git commit -q -am "Soak dosa rice for less time"', tag='commit')
    l.run('git push -u origin faster-dosa', tag='push')
    api(l, 'pulls -f title="Faster dosa" -f head=faster-dosa -f base=main -f body="Soak for 2 hours instead of 6." --jq .number', 'pr')
    sha = l.run('git rev-parse HEAD', show=False).strip()
    api(l, f'pulls/5/comments -f body="2 hours is too short for urad dal. Try 4?\n\n```suggestion\nSoak 4 hours. Grind. Ferment overnight.\n```" -f commit_id={sha} -f path=dosa.md -F line=7 -f side=RIGHT --jq .id', 'suggest')
    api(l, 'pulls/5/reviews -f event=APPROVE -f body="Looks good"', 'e_approve_own')
    api(l, 'pulls/5/reviews -f event=COMMENT -f body="One suggestion on the soaking time."  --jq .state', 'review_comment')
    l.save()

def part_review_fix():
    l = Lab('gh17b', cwd='~/recipe-book')
    l.edit('dosa.md', DOSA.replace('- salt', '- 1 tsp salt').replace('Soak 6 hours', 'Soak 4 hours'), tag='edit')
    l.run('git commit -q -am "Soak 4 hours, as suggested in review"', tag='commit')
    l.run('git push', tag='push')
    api(l, 'pulls/5/merge -X PUT -f merge_method=merge --jq .message', 'merge')
    l.run('git switch -q main && git pull -q && git push -q origin --delete faster-dosa && git branch -q -d faster-dosa', show=False)
    l.save()

# ---- gh19: README + licence + profile
README_BOOK = """# Family Recipe Book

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
"""

def part_readme():
    l = Lab('gh19', cwd='~/recipe-book')
    l.run('git switch main && git pull -q', show=False)
    l.edit('README.md', README_BOOK, tag='readme')
    l.run('curl -s https://api.github.com/licenses/mit | python3 -c "import json,sys; print(json.load(sys.stdin)[\'body\'].replace(\'[year]\', \'2026\').replace(\'[fullname]\', \'Naveen Bandla\'), end=\'\')" > LICENSE && head -3 LICENSE', tag='license')
    l.run('git add README.md LICENSE && git commit -q -m "Add README and MIT licence"', tag='commit')
    l.run('git push', tag='push')
    l.save()

PROFILE = """### Hi, I'm Naveen

I make free, animated data engineering lessons on YouTube: **[Data In Motion](https://www.youtube.com/@DataInMotionYT)**.

Every run, number and error on screen is real.

**Series and their code**
- Git & GitHub in Motion: [git-github-in-motion](https://github.com/naveenbandladata-creator/git-github-in-motion)
- Airflow in Motion: [airflow-in-motion](https://github.com/naveenbandladata-creator/airflow-in-motion)
- Spark UI in Motion: [spark-ui-labs](https://github.com/naveenbandladata-creator/spark-ui-labs)
"""

def part_profile():
    l = Lab('gh19b')
    l.run('git clone -q https://github.com/naveenbandladata-creator/naveenbandladata-creator.git profile', show=False)
    l.cwd = HOMEDIR + '/profile'
    l.edit('README.md', PROFILE, tag='profile')
    l.run('git add README.md && git commit -q -m "Add profile README" && git push -q -u origin main && git log --oneline', tag='push')
    l.save()

# ---- gh18: fork + PR upstream
def part_fork():
    l = Lab('gh18')
    l.run('git clone https://github.com/naveenbandladata-creator/spoon-knife.git', tag='clone')
    l.run('cd spoon-knife', tag='cd')
    l.run('git remote -v', tag='remote_v1')
    l.run('git remote add upstream https://github.com/octocat/Spoon-Knife.git', tag='upstream')
    l.run('git remote -v', tag='remote_v2')
    l.run('git fetch upstream', tag='fetch_upstream')
    l.run('git status', tag='status')
    l.run('git switch -c add-recipe-link', tag='branch')
    l.save()

def part_fork_pr():
    l = Lab('gh18b', cwd='~/spoon-knife')
    l.edit('family-recipe-book.md', 'Practice from the Git & GitHub in Motion series:\nhttps://github.com/naveenbandladata-creator/family-recipe-book\n', tag='edit')
    l.run('git add family-recipe-book.md && git commit -q -m "Add a link to the Family Recipe Book demo"', tag='commit')
    l.run('git push -u origin add-recipe-link', tag='push')
    l.run('gh api repos/octocat/Spoon-Knife/pulls -f head=naveenbandladata-creator:add-recipe-link -f base=main -f title="Add a link to the Family Recipe Book demo" '
          '-f body="Practice pull request from the Git & GitHub in Motion series (Data In Motion). Thanks for keeping this practice repo open!" --jq .html_url', tag='pr_upstream')
    return
    l.run('gh pr create --repo octocat/Spoon-Knife --head naveenbandladata-creator:add-recipe-link --title "Add a link to the Family Recipe Book demo" '
          '--body "Practice pull request from the Git & GitHub in Motion series (Data In Motion). Thanks for keeping this practice repo open!"', tag='pr_upstream')
    l.save()

# ---- gh20: errors clinic 2
def part_errors():
    l = Lab('gh20')
    # 1. push from a repo with no commits
    l.run('mkdir new-book && cd new-book && git init -q', show=False); l.cwd = HOMEDIR + '/new-book'
    l.run(f'git remote add origin {URL}', show=False)
    l.run('git push -u origin main', tag='e_src_refspec')
    # 2. remote already exists
    l.run(f'git remote add origin {URL}', tag='e_remote_exists')
    # 3. unrelated histories
    l.edit('idli.md', '# Idli\n\n- 2 cups idli rice\n- 1 cup urad dal\n')
    l.run('git add idli.md && git commit -q -m "Add idli"', show=False)
    l.run('git pull origin main', tag='e_unrelated')
    # 4. new branch with no upstream
    l.cwd = HOMEDIR + '/recipe-book'
    l.run('git switch -q main && git pull -q', show=False)
    l.run('git switch -c add-upma', tag='new_branch')
    l.run('git push', tag='e_no_upstream')
    l.run('git switch -q main', show=False)
    # 5. rejected (fetch first): office pushed, laptop did not pull
    l.run('git -C ../office-book pull -q', show=False)
    l.edit('../office-book/biryani.md', BIR1.replace('2 onions', '3 onions'))
    l.run('git -C ../office-book commit -q -am "More onions" && git -C ../office-book push -q', tag='office_push')
    l.edit('chai.md', CHAI2.replace('2 tsp sugar', '1.5 tsp sugar').replace('Simmer 3 minutes', 'Simmer 4 minutes'))
    l.run('git commit -q -am "Simmer chai longer"', show=False)
    l.run('git push', tag='e_rejected')
    # 6. divergent branches on pull
    l.run('git pull', tag='e_divergent')
    l.run('git pull --no-rebase', tag='fix_merge')
    l.run('git push', tag='push_ok')
    l.run('git log --oneline --graph -5', tag='graph')
    l.save()

if __name__ == '__main__':
    globals()['part_' + sys.argv[1]]()
