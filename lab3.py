"""Real GitHub runs for Git & GitHub in Motion, Phase 3 (episodes gh21..gh29): GitHub Actions, Pages, releases...
Runs against the real github.com/naveenbandladata-creator/family-recipe-book. Run part by part: python3 lab/lab3.py <part>
Transcripts -> lab/transcripts/ghNN*.json. Workflow results are read back with the REST API (actions/runs, jobs).
"""
import json, os, sys, time, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lab2 import Lab, ENV, HOMEDIR, R
from lab import CHAI1

HELLO = """name: Hello robot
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
"""
CHECK_YML = """name: Check recipes
on: pull_request
jobs:
  check:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v5
      - name: Every recipe has a title, ingredients and a method
        run: python3 .github/check_recipes.py
"""
CHECK_PY = """import glob, sys
bad = 0
for f in sorted(glob.glob('*.md')):
    if f == 'README.md':
        continue
    lines = [l.rstrip() for l in open(f) if l.strip()]
    ok = (lines and lines[0].startswith('# ')
          and any(l.startswith('- ') for l in lines)
          and any(not l.startswith(('#', '- ')) for l in lines))
    print(('ok    ' if ok else 'FAIL  ') + f)
    bad += not ok
if bad:
    print(bad, 'recipe(s) need a title, ingredients (- lines) and a method')
sys.exit(1 if bad else 0)
"""
SECRET_YML = """name: Shop order
on: push
jobs:
  order:
    runs-on: ubuntu-latest
    steps:
      - name: Use the shop password
        env:
          PW: ${{ secrets.SHOP_PASSWORD }}
        run: |
          if [ -z "$PW" ]; then echo "::error::SHOP_PASSWORD is not set"; exit 1; fi
          echo "Logging in to the shop with: $PW"
          echo "Password length: ${#PW}"
"""
UPMA_BAD = '# Upma\n\nRoast rava. Add water and salt. Cook 5 minutes.\n'
UPMA_OK = '# Upma\n\n- 1 cup rava\n- 2 cups water\n- 1 tsp salt\n\nRoast rava. Add water and salt. Cook 5 minutes.\n'

def gh(l, args, tag=None):
    return l.run(f'gh api {R}/{args}', tag=tag, show=tag is not None)

def wait_run(l, sha, tag, name=None):
    """Wait for the workflow run of commit sha (optionally by workflow name); save run + jobs summary as a step."""
    for _ in range(60):
        time.sleep(10)
        out = subprocess.run(['gh', 'api', f'{R}/actions/runs?head_sha={sha}'], capture_output=True, text=True, env=ENV).stdout
        runs = [r for r in json.loads(out or '{}').get('workflow_runs', []) if not name or r['name'] == name]
        if runs and all(r['status'] == 'completed' for r in runs):
            break
    res = []
    for r in runs:
        jobs = json.loads(subprocess.run(['gh', 'api', f"{R}/actions/runs/{r['id']}/jobs"], capture_output=True, text=True, env=ENV).stdout)
        steps = [(s['name'], s['conclusion']) for j in jobs.get('jobs', []) for s in j.get('steps', [])]
        res.append(dict(id=r['id'], name=r['name'], event=r['event'], conclusion=r['conclusion'], url=r['html_url'], steps=steps))
    l.steps.append(dict(tag=tag, runs=res))
    print(f'[{l.name}] RUN {tag}:', json.dumps(res, indent=1), flush=True)
    return res

def head(l):
    return l.run('git rev-parse HEAD', show=False).strip()

def part_hello():
    l = Lab('gh21', cwd='~/recipe-book')
    l.run('git switch -q main && git pull -q', show=False)
    l.edit('.github/workflows/hello.yml', HELLO, tag='edit')
    l.run('git add .github/workflows/hello.yml && git commit -q -m "Add a hello robot (GitHub Actions)"', tag='commit')
    l.run('git push', tag='push')
    wait_run(l, head(l), 'run')
    l.save()

def part_secret_missing():
    l = Lab('gh23a', cwd='~/recipe-book')
    l.edit('.github/workflows/shop.yml', SECRET_YML, tag='edit')
    l.run('git add .github/workflows/shop.yml && git commit -q -m "Robot uses the shop password"', tag='commit')
    l.run('git push', tag='push')
    wait_run(l, head(l), 'run', 'Shop order')
    l.save()

def part_check():
    l = Lab('gh22', cwd='~/recipe-book')
    l.edit('.github/workflows/check-recipes.yml', CHECK_YML, tag='edit_yml')
    l.edit('.github/check_recipes.py', CHECK_PY, tag='edit_py')
    l.run('python3 .github/check_recipes.py', tag='local_run')
    l.run('git log --oneline -1', tag='commit')   # pushed in the first try: "Check every recipe on pull requests" 
    l.run('git switch -c upma-recipe', tag='branch')
    l.edit('upma.md', UPMA_BAD, tag='edit_bad')
    l.run('git add upma.md && git commit -q -m "Add upma"', tag='commit_bad')
    l.run('git push -u origin upma-recipe', tag='push_bad')
    gh(l, 'pulls -f title="Add upma" -f head=upma-recipe -f base=main -f body="Quick breakfast recipe." --jq .number', 'pr')
    wait_run(l, head(l), 'run_bad', 'Check recipes')
    l.edit('upma.md', UPMA_OK, tag='edit_ok')
    l.run('git commit -q -am "Add upma ingredients"', tag='commit_ok')
    l.run('git push', tag='push_ok')
    wait_run(l, head(l), 'run_ok', 'Check recipes')
    l.save()

def part_check_merge(pr):
    l = Lab('gh22b', cwd='~/recipe-book')
    gh(l, f'pulls/{pr}/merge -X PUT -f merge_method=merge --jq .message', 'merge')
    l.run('git switch -q main && git pull -q && git branch -q -d upma-recipe', show=False)
    l.save()

def part_secret_ok():
    l = Lab('gh23b', cwd='~/recipe-book')
    l.run('git switch -q main && git pull -q', show=False)
    l.edit('chai.md', open(os.path.join(HOMEDIR, 'recipe-book', 'chai.md')).read().replace('Simmer 4 minutes', 'Simmer 4 minutes. Serve hot'), tag='edit')
    l.run('git commit -q -am "Serve chai hot"', tag='commit')
    l.run('git push', tag='push')
    wait_run(l, head(l), 'run', 'Shop order')
    l.save()

def part_release():
    l = Lab('gh26', cwd='~/recipe-book')
    l.run('git switch -q main && git pull -q', show=False)
    l.run('git tag -a v1.0 -m "Edition 1.0: 7 recipes"', tag='tag')
    l.run('git tag', tag='tags')
    l.run('git show v1.0 --stat | head -8', tag='show')
    l.run('git push origin v1.0', tag='push_tag')
    gh(l, 'releases -f tag_name=v1.0 -f name="Edition 1.0" -f body="The first printed edition of the family recipe book: chai, biryani, dosa, paneer, rasam, upma, and more." --jq .html_url', 'release')
    l.save()

def part_labels():
    l = Lab('gh27', cwd='~/recipe-book')
    gh(l, 'labels --jq ".[].name"', 'labels_default')
    gh(l, 'labels -f name=festival -f color=f9a825 -f description="Recipes for festivals" --jq .name', 'label_new')
    gh(l, 'milestones -f title="Diwali menu" -f description="Sweets and snacks before Diwali" --jq .number', 'milestone')
    gh(l, 'issues -f title="Add gulab jamun" -f body="For the Diwali menu." -f "labels[]=festival" -F milestone=1 --jq .number', 'issue')
    gh(l, 'issues -f title="Add mysore pak" -f body="Also for Diwali." -f "labels[]=festival" -F milestone=1 --jq .number', 'issue2')
    l.save()


BAD_YML = """name: Broken robot
on: push
jobs:
  hello:
    runs-on: ubuntu-latest
    steps:
      - name: Say hello
         run: echo "hello"
"""
def part_errors_a():
    l = Lab('gh29a', cwd='~/recipe-book')
    l.run('git switch -q main && git pull -q && git switch -c broken-robot', tag='branch')
    l.edit('.github/workflows/broken.yml', BAD_YML, tag='edit_bad_yml')
    l.run('git add .github && git commit -q -m "Add a broken robot" && git push -q -u origin broken-robot', tag='push_bad_yml')
    wait_run(l, head(l), 'run_bad_yml')
    l.run('git rm -q .github/workflows/broken.yml', show=False)
    l.edit('.github/workflow/robot.yml', HELLO.replace('Hello robot', 'Lost robot'), tag='edit_wrong_folder')
    l.run('git add .github && git commit -q -m "Robot in the wrong folder" && git push -q', tag='push_wrong_folder')
    wait_run(l, head(l), 'run_wrong_folder')
    l.run('ls .github', tag='ls_github')
    l.save()


def part_release_local():
    l = Lab('gh26', cwd='~/recipe-book')
    l.run('git fetch --tags', tag='fetch_tags')
    l.run('git tag', tag='tags')
    l.run('git show v1.0 --stat | head -6', tag='show')
    l.save()

def part_protect():
    l = Lab('gh25', cwd='~/recipe-book')
    l.run('git switch -q main && git pull -q', show=False)
    l.edit('chai.md', open(os.path.join(HOMEDIR, 'recipe-book', 'chai.md')).read().replace('Serve hot', 'Serve hot with biscuits'), tag='edit')
    l.run('git commit -q -am "Serve chai with biscuits"', tag='commit')
    l.run('git push', tag='e_protected')
    l.run('git switch -c chai-biscuits', tag='branch')
    l.run('git push -u origin chai-biscuits', tag='push_branch')
    gh(l, 'pulls -f title="Serve chai with biscuits" -f head=chai-biscuits -f base=main -f body="Via a pull request, as main is protected." --jq .number', 'pr')
    wait_run(l, head(l), 'run', 'Check recipes')
    l.run('git switch -q main && git reset -q --hard origin/main', show=False)
    # a pull request whose check fails cannot be merged
    l.run('git switch -c no-method', tag='branch2')
    l.edit('halwa.md', '# Halwa\n\n- 1 cup rava\n- 1 cup sugar\n', tag='edit2')
    l.run('git add halwa.md && git commit -q -m "Add halwa" && git push -q -u origin no-method', tag='push2')
    gh(l, 'pulls -f title="Add halwa" -f head=no-method -f base=main -f body="Forgot the method." --jq .number', 'pr2')
    wait_run(l, head(l), 'run2', 'Check recipes')
    l.save()

def part_protect_merge(pr_ok, pr_bad):
    l = Lab('gh25b', cwd='~/recipe-book')
    gh(l, f'pulls/{pr_bad}/merge -X PUT -f merge_method=merge', 'e_merge_blocked')
    gh(l, f'pulls/{pr_ok}/merge -X PUT -f merge_method=merge --jq .message', 'merge_ok')
    l.run('git switch -q main && git pull -q && git log --oneline -3', tag='log')
    l.save()

if __name__ == '__main__':
    fn = globals()['part_' + sys.argv[1]]
    fn(*sys.argv[2:])
