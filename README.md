# app-design-director

An [agent skill](https://agentskills.io/specification) by **Saifur Rahman Nirob** ([@snirob786](https://github.com/snirob786)).

## When to use it

You want to design, review or redesign a mobile app screen. Chooses a design mode for the app and its users, checks the current market, then builds a studio to compare old and new versions, palettes, photos, motion and screen sizes, with a prompt to continue.

## What is inside

- `SKILL.md`: the full process, from understanding the app to handing over the design
- `references/`: how to choose a design mode and settle conflicting user needs
- `assets/studio-template.html`: the comparison studio
- `assets/example/`: a worked example with a made-up expense app
- `scripts/`: builds the studio and checks its layouts, palettes and user profiles

## Requirements

The automatic checks need Python 3 and Playwright:

```bash
pip install playwright
playwright install chromium
```

Try the example:

```bash
python3 scripts/build_studio.py assets/example studio.html
python3 scripts/check_studio.py studio.html
```

## Install

```bash
git clone https://github.com/niroblabs/app-design-director.git ~/.claude/skills/app-design-director
```

It then loads automatically when needed, or you can call it with `/app-design-director`.

More skills: [niroblabs/skills](https://github.com/niroblabs/skills)

## License

MIT, see [LICENSE](LICENSE). The example photos are under the Pexels license, see [CREDITS.md](CREDITS.md).
