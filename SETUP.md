# Setting the project up on your Mac — step by step

Each line: what to type, then what it does. Type one line, press Enter, wait for the cursor to come back.

## 1. Open Terminal
Cmd + Space, type `terminal`, Enter. A window with a blinking cursor appears.

## 2. Install Python (once per computer)
```
brew install python@3.12
python3 --version
```
First line installs the language. Second prints `Python 3.12.x` to confirm.
(No Homebrew? Download Python from python.org instead.)

## 3. Unzip the project and go into it
Unzip `brno-accidents.zip` into your home folder (double-click it in Finder), then:
```
cd ~/brno-accidents
```
`cd` = change directory = go inside the folder.

## 4. Create the private box of libraries and switch it on
```
python3 -m venv .venv
source .venv/bin/activate
```
Your prompt now begins with `(.venv)`. **Every time you open a new Terminal**, run
`cd ~/brno-accidents` and the `source` line again.

## 5. Install the libraries
```
pip install -r requirements.txt
```
Installs pandas, scikit-learn, matplotlib, jupyter, mlxtend, river and the rest. 2–4 minutes.

## 6. Put the raw data in place
The file `data/nehody.csv` (63 MB) is not inside the zip. Either copy the one you have into
`data/`, or download "Dopravní nehody" as CSV from https://data.brno.cz and save it as
`data/nehody.csv`.

## 7. Rebuild the derived data (optional — they are already in the zip)
```
python -m src.build_data
```
Prints `done: (34802, 34) (34802, 38) (27841, 35) (6961, 35)`. If you see exactly that, the
pipeline is reproduced.

## 8. Open the notebooks
```
code .
```
(If `code` is not found: open VS Code, Cmd+Shift+P, "Shell Command: Install 'code' command in PATH".)
In VS Code: install the **Python** and **Jupyter** extensions; open `notebooks/01_data_understanding.ipynb`;
top right **Select Kernel** → the one with `.venv`; then **Run All**. Do the same for 02 … 06.

Notebook 03 takes ~5 minutes (SVM), notebook 06 ~6 minutes (forests, stream). The others seconds.

## 9. Save to git / GitHub
```
git init
git branch -m main
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git add .
git commit -m "Brno accidents project"
```
Then create an empty public repository on github.com and follow its "push an existing repository"
lines. `.gitignore` already keeps `.venv/` and `data/nehody.csv` out.

## If something goes wrong
- `No module named pandas` → the box is not on: `source .venv/bin/activate`.
- `FileNotFoundError: ../data/...` → you opened the notebook from the wrong folder; open the whole
  `brno-accidents` folder in VS Code (`code .` from inside it).
- A cell is slow → that's the SVM or the forest; wait, it finishes.
