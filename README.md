# Naming, a kit of [furb](https://github.com/uael/furb2)

A session that you begin with no name gets one of two to four words, such as `Repair the tracker login`, as soon as your words name some work. The agent that answers you gives it in the same reply, so it takes no other model and no second request.

To begin, type `/install uael/furb-naming`.

- The first session of a folder stays `main`. A name that you give, by `/rename` or as you begin a session, stays too.
- A greeting or a test names no work: the session waits for words that do.
- Agents that another agent began have the name that it gave them.

`nameless` under `[kits.naming]` says which names count as none, `'main\d+'` where you say nothing: with `'main\d*'` the first session of a folder gets a name too. `/kits naming` shows the kit, and a press there turns it off.
