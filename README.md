### Outbreak Zville v0.22 is up (FINAL) - No longer in development

Simulation of zombie-virus spread in a small isolated place.
It's based on few factors like percentage chance to survive zombie-human encounter,
speed of zombie, potential for resistance, zombie behaviour, virus latency.
Default values predict that it takes around __one hour for zombies to wipe out a village__ of size
200-2500.
It seems, that there are also considerable chances it can be stopped.
There is also more personal scope of zombie encounter. When virus reaches certain
home, focus is changed to present family versus zombies battle.
User can determine size and names for village and family or choose random.
Simulation runs in command line interface, has basic ascii graphic and
is written in procedural python with standard library (python3+ compatibility).

![Imgur](https://i.imgur.com/d5SR4Qv.png)

## How to run — the easy way (single file)

`outbreak-zville.py` is the whole game in one file: code and all name lists
embedded, standard library only, **no dependencies and no data files**.
You can run it from any folder.

All you need is **Python 3.6 or newer**:

**Windows**

1. Install Python from <https://www.python.org/downloads/> — tick
   **"Add Python to PATH"** in the first installer screen.
2. Get the file: green **Code** button → **Download ZIP**, then extract
   (or just download `outbreak-zville.py` alone).
3. Double-click `outbreak-zville.py`, or open a terminal in the folder and run:

   ```
   python outbreak-zville.py
   ```

   If `python` is not recognized, try `py outbreak-zville.py`.

**Linux / macOS**

```
python3 outbreak-zville.py
```

That's it. Play with the menu: random simulation, custom village and
family, three simulation speeds (step-by-step, timed, instant).

## The original multi-file layout

The game also runs as three scripts plus a `dictio/` folder with name
lists. In that layout it must be launched **from the repository folder**
(it reads `dictio/` via relative paths):

```
python3 start-zville.py
```

## Older instructions / wiki

The original wiki still exists
([Installation Instructions](https://github.com/jaggiJ/Outbreak-Zville/wiki/Installation-Instructions)),
but note its commands are outdated: they reference `outbreak_zville` /
`start_zville.py` with underscores, while the repository uses hyphens
(`outbreak-zville`, `start-zville.py`). Ignore the "build Python from
source" and virtualenv sections — plain Python 3 is all the game needs.