# naming: a session with no name of its own gets one from its agent, once that knows what its person wants
async def MINE():
  if nameless(): yield "# My session has no name yet\nnameless()"
if "sets_up" not in __builtins__: FIRST = {"to_name": lambda: nameless()}  # for furb 0.5
vars(me).update({"words": 0} | vars(me))
ASKS = """This session has no name yet. As soon as the words of its person name some work, begin your program with name_session("Repair the tracker login"): two to four words that say what he wants there, in his language, as a title. A greeting, a thank you or a test names no work."""

def nameless(): return ASKS if _nameless() else None

def _nameless():
  """The first session of a folder, once a person wants that, and with a furb that does not name the further ones itself those too."""
  return (settings["main"] if me.name == "main" else re.fullmatch(r"main\d+", me.name) and "unnamed" not in kits.get("agents", {})) and not getattr(me, "by", "")

def name_session(name):
  # A fault would end the program, and with it the work that he waits for: so what is wrong is told, and the rest goes on.
  name = " ".join(str(name).split()).strip("\"'`*#. ")
  if not _nameless(): tell("naming", f"Its name is {me.name} already, and that stays. rename() gives another one when its person wants it")
  elif not 2 <= len(name.split()) <= 4 or len(name) > 48: tell("naming", f"{name!r} is no title of two to four words. {ASKS}")
  else: call("furb", {"do": "name", "in": "", "name": name}).heard = True

@on("say")
def _hear(who, *_):
  """It comes twice more while there is no name, since the first words can be a greeting."""
  if who[0] != "@" or " to @" in who or not _nameless(): return
  me.words += 1
  if me.words in (4, 12): tell("naming", ASKS)
