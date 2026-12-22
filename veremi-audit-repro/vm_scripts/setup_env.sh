#!/bin/bash
# Create an isolated venv on the uiu VM (no ensurepip available -> bootstrap pip via get-pip.py)
set -e
cd ~/V2X_SECURITY/repro-veremi-audit
rm -rf .venv
python3 -m venv --without-pip .venv
python3 - <<'PY'
import urllib.request
urllib.request.urlretrieve("https://bootstrap.pypa.io/get-pip.py", "get-pip.py")
PY
.venv/bin/python get-pip.py -q
.venv/bin/pip install -q -r veremi-audit/workspace/requirements.txt requests
.venv/bin/pip freeze > pip_freeze.txt
.venv/bin/python --version >> pip_freeze.txt
echo SETUP_DONE
