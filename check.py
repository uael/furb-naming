"""What the kit naming holds, each with its planted fault. In the folder of furb: PYTHONPATH=check uv run -q --no-project -p 3.14 python -B ../furb-naming/check.py
The plays at the end run in the real furb, once that is built: --with pyte before python."""
import pathlib, sys
from kit import prove

def wish(w):
  """A session that has a number for a name begins with the wish for one and hears it again at his fourth words. main, one that another agent began and one to which somebody gave a name never do"""
  assert "has no name yet" not in w.past() + w.go("me.words = 3") + w.go("@Please repair the login")
  w.go("me.name, me.words = 'main2', 0")
  assert "has no name yet" in w.go("print(nameless())") and "has no name yet" not in w.go("@Hello") + w.go("@Hello again") + w.go("@So?")
  assert "has no name yet" in w.go("@Please repair the login")
  for so in "me.by = 'main'", "me.by, me.name = '', 'Blue moon'":
    w.go(f"me.words = 3; {so}")
    assert "has no name yet" not in w.go("@Please repair the login") + w.go("print(nameless())"), so

def named(w, code):
  """The names that this program gave, with what the agent read of it."""
  gave = []
  w.furb = lambda line: gave.append(line["name"])
  return w.go(code + "; print('it went on')"), gave

def title(w):
  """A name has two to four words, and one that is no title costs the work behind it nothing"""
  w.go("me.name = 'main2'")
  for name in "Login", "Repair the login of my old tracker", "x" * 30 + " " + "y" * 30:
    read, gave = named(w, f"name_session({name!r})")
    assert not gave and "is no title" in read and "it went on" in read, (name, gave, read)
  assert named(w, "name_session('  Repair the  login. ')")[1] == ["Repair the login"]

def stays(w):
  """A name that a person gave stays, main does until he wants a name for the first session of a folder too, and what furb names itself is left to it"""
  w.go("me.name = 'Blue moon'")
  read, gave = named(w, "name_session('Repair the login')")
  assert not gave and "Its name is Blue moon already" in read and "it went on" in read, (gave, read)
  assert not named(w, "me.name = 'main'; name_session('Repair the login')")[1] and named(w, "me.name = 'main2'; name_session('Repair the login')")[1]
  w.load("naming", (w.kits["naming"] / "agent.py").read_text(), main=True)
  assert named(w, "me.name = 'main'; name_session('Repair the login')")[1]
  assert not named(w, "kits['agents'] = {'unnamed': 1}; me.name = 'main2'; name_session('Repair the login')")[1], "furb names this one itself"

STAYS = r"""naming window 9 | The first session of a folder gets a name from the first words that name work, once he wants that. One that he gives stays, and he reads nothing of what the agent is told for it
set kits.naming.main true
model name_session("Check")\nname_session("Check the total")\nsay("I look at the total")
open 120x40
type The total of the shop is wrong
key enter
see I look at the total
see Check the total
gone is no title
gone no name yet
type /rename Blue moon
key enter
see Blue moon
gone Check the total
model name_session("Another good name")\nsay("Still blue")
type Go on
key enter
see Still blue
see Blue moon
gone Another good name"""

if __name__ == "__main__":
  here, only = str(pathlib.Path(__file__).resolve().parent), sys.argv[1:]
  if not only: prove(here, {wish: ("me.words in (4, 12)", "False"), title: ("not 2 <= len(name.split()) <= 4 or", ""), stays: [('settings["main"] if me.name == "main" else re.fullmatch(r"main\\d+", me.name)', "True"), ('settings["main"] if', "0 if"), ('"unnamed" not in kits.get("agents", {})', "True")]})
  from play import prove as shows
  shows(here, {"stays": (STAYS, ("if not _nameless(): tell", "if False: tell"))})
