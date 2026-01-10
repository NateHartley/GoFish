
# Go Fish

### Initialise venv on local machine
1. `git clone <repo>`
2. `cd PATH/GoFish`
3. `python3 -m venv venv`
4. `source venv/bin/activate`
5. `pip install -r requirements.txt`

### Run
`python3 ./src/GoFish.py`

### Fixes for macOS if pip / pygame are not recognised (venv not being activated properly)
1. `rm -rf venv`
2. `/opt/homebrew/bin/python3 -m venv venv` (outside of src directory)
3. `./venv/bin/python -m pip install --upgrade pip`
4. `./venv/bin/python -m pip install pygame`
5. Then run main file with `./venv/bin/python GoFish.py`, or change Python interpreter to venv file so you can just type `python3 GoFish.py`
6. Confirm its working by opening new zsh terminal and running `which python` which should return the path of your venv directory
(If you've already done this and then it breaks again but was working before, activate it again with `source venv/bin/activate`)