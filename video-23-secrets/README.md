# Episode 23: Secrets: passwords done right

Real commands and outputs against https://github.com/naveenbandladata-creator/family-recipe-book (git 2.43.0).
Where the video says "explained, not filmed", there is nothing to run here.

The secret SHOP_PASSWORD was added on the website (Settings > Secrets and variables > Actions > New repository secret). Its value is a fake demo value.

Edit `.github/workflows/shop.yml` in any text editor so it contains:

```
name: Shop order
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
```

```console
$ git add .github/workflows/shop.yml && git commit -q -m "Robot uses the shop password"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   5903556..7d43e0f  main -> main
```

GitHub Actions run: **Shop order** (push) -> failure  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48994959695

Edit `chai.md` in any text editor so it contains:

```
# Masala Chai

- 1 cup water
- 1 cup milk
- 2 tsp tea leaves
- 1.5 tsp sugar
- 2 pinches cardamom
- 1 small piece ginger

Boil water, add tea, milk, sugar. Simmer 4 minutes. Serve hot.
```

```console
$ git commit -q -am "Serve chai hot"
```

```console
$ git push
To https://github.com/naveenbandladata-creator/family-recipe-book.git
   7a945ac..5206280  main -> main
```

GitHub Actions run: **Shop order** (push) -> success  https://github.com/naveenbandladata-creator/family-recipe-book/actions/runs/48996436320


Real Actions log (`gh23_missing.log`, timestamps removed):

```text
Current runner version: '2.338.2'
##[group]Runner Image Provisioner
Hosted Compute Agent
Version: 20261111.635
Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Build Date: 2026-11-11T01:49:01Z
Worker ID: {26a11296-eb3d-4967-ae54-d6c49cac2cf4}
Region: centralus
Cloud: Azure
##[endgroup]
##[group]Operating System
Ubuntu
26.04.1
LTS
##[endgroup]
##[group]Runner Image
Image: ubuntu-26.04
Version: 20261129.15.1
Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
##[endgroup]
##[group]GITHUB_TOKEN Permissions
Contents: read
Metadata: read
Packages: read
##[endgroup]
Secret source: Actions
Cache mode: write
Prepare workflow directory
Prepare all required actions
Complete job name: order
##[group]Run if [ -z "$PW" ]; then echo "::error::SHOP_PASSWORD is not set"; exit 1; fi
if [ -z "$PW" ]; then echo "::error::SHOP_PASSWORD is not set"; exit 1; fi
echo "Logging in to the shop with: $PW"
echo "Password length: ${#PW}"
shell: /usr/bin/bash -e {0}
env:
  PW: 
##[endgroup]
##[error]SHOP_PASSWORD is not set
##[error]Process completed with exit code 1.
Cleaning up orphan processes
```

Real Actions log (`gh23_ok.log`, timestamps removed):

```text
Current runner version: '2.338.2'
##[group]Runner Image Provisioner
Hosted Compute Agent
Version: 20261111.635
Commit: b8a594ea514ff44cadb5342986c68b1eac6e22ed
Build Date: 2026-11-11T01:49:01Z
Worker ID: {046af725-54a6-4394-bd7b-00be8bb4db24}
Region: eastus2
Cloud: Azure
##[endgroup]
##[group]Operating System
Ubuntu
26.04.1
LTS
##[endgroup]
##[group]Runner Image
Image: ubuntu-26.04
Version: 20261129.15.1
Included Software: https://github.com/actions/runner-images/blob/ubuntu26/20261129.15/images/ubuntu/Ubuntu2604-Readme.md
Image Release: https://github.com/actions/runner-images/releases/tag/ubuntu26%2F20261129.15
##[endgroup]
##[group]GITHUB_TOKEN Permissions
Contents: read
Metadata: read
Packages: read
##[endgroup]
Secret source: Actions
Cache mode: write
Prepare workflow directory
Prepare all required actions
Complete job name: order
##[group]Run if [ -z "$PW" ]; then echo "::error::SHOP_PASSWORD is not set"; exit 1; fi
if [ -z "$PW" ]; then echo "::error::SHOP_PASSWORD is not set"; exit 1; fi
echo "Logging in to the shop with: $PW"
echo "Password length: ${#PW}"
shell: /usr/bin/bash -e {0}
env:
  PW: ***
##[endgroup]
Logging in to the shop with: ***
Password length: 8
Cleaning up orphan processes
```
