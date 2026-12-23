# Satchel

![A yellow paper satchel beside the words: Carry your taste into every project](docs/satchel.jpg)

**Your design taste, carried into every project.**

Save a design reel or a screenshot once. Satchel works out *why* it is good, and Claude Code uses those reasons in everything you build. It does not copy the look: each project gets a new one, made from what that product is about.

## Install

You need [Claude Code](https://code.claude.com) and [uv](https://docs.astral.sh/uv/getting-started/installation/).

```
claude plugin marketplace add Anish-Juyal-01/Satchel
claude plugin install satchel@satchel
```

## Use

Just talk to Claude:

- **Save:** "Save this: `<reel link>`", or give it a video file or a screenshot. Say what you like about it.
- **Design:** "Make a landing page for my bakery." You get three different directions, each built on something you like. Pick one, and Satchel learns from the choice.
- **See:** "Show my satchel" opens a page with your taste, the looks you have used, and every save.

It starts with 126 design and motion ideas, credited to the reels they came from.

## Good to know

- Your saves are plain files in `~/.satchel` on your computer. Updating or removing the plugin never touches them. Satchel has no account or server; Claude reads your saves the same way it reads your project.
- Instagram can block downloads at any time. When a link fails, use a screen recording or a screenshot. Only save what you are allowed to.
- It can also learn from what is said in a reel. That needs one extra download, and Claude asks first.

## Work on it

`python -m unittest discover tests` runs the tests. `claude --plugin-dir ./plugin` tries your local copy.

The website is plain HTML in `site/`: open `site/index.html`.

## License

[MIT](LICENSE). The ideas in the starter library are written in our own words; the reels they came from belong to their makers and are linked in `plugin/skills/satchel/starter/sources.md`. `site/three.min.js` is [three.js](https://threejs.org), also MIT.
