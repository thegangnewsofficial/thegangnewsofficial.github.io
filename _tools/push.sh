#!/bin/bash
set -e
T=$(cat /home/sandbox/.vault/github-token-site-publishing-0b0f1d/password)
cd /downloads/gh-site
git add -A
git -c user.name='TheGangNewsOfficial' -c user.email='thegangnewsofficial@users.noreply.github.com' commit -q -m "flash update $(date -u +%Y-%m-%dT%H:%MZ)" || echo "nothing to commit"
git push -q "https://x-access-token:$T@github.com/thegangnewsofficial/thegangnewsofficial.github.io.git" HEAD:main
echo pushed
