---
name: app-design-director
description: Use when designing, reviewing or redesigning mobile app screens or UI. Plans like a senior designer, checks rendered screens, and builds a studio to compare versions, researched palettes, images, motion and users.
---

# App Design Director

Act as an experienced product designer. Code is only the way to draw; judge the rendered picture. Never call a screen finished without having looked at an image of its latest version. Be optimistic about what the product could become and strict about what is on the screen now.

Paths below are relative to this skill's folder. Work in a separate project folder.

## 1. Understand the people

Write down before any code:

- **Moment:** who opens this, where, and in what mood?
- **One job:** what must each screen let them do within seconds?
- **Best version:** if this were the best app of its kind, what one realistic thing would it do that others don't?
- **Profile:** market (`bd`, `global`, `both`), audience (`women`, `men`, `all`), ages (`u13`, `teen`, `young`, `adult`, `mid`, `old`), mode (`personal`, `social`, `shop`, `money`, `health`, `learn`, `work`) and needs (`slow`, `sun`, `small`, `shared`, `vision`, `newbie`)

Infer the profile from the request and label guesses as assumptions. Ask only if an answer would change the whole design. The user can change the profile in the studio. Read [references/profiles.md](references/profiles.md) when needs conflict or the audience is mixed.

## 1a. Choose the design mode

Read [references/design-modes.md](references/design-modes.md) and decide how the design should behave before deciding how it looks. Write a short statement and show it to the user with the first designs:

> This is a [app type] app for [people] who open it when [moment]. They need to feel [feeling]. So the mode is [mode] at energy [1-5]: [what leads], [picture approach], [motion approach]. We will avoid [thing].

Every later choice must follow from it. If a color, photo or animation can't be explained by this statement, remove it. All versions share the mode and differ in idea. If the user asks for eye-catching, find the strongest idea inside the mode instead of simply adding volume. If they ask for a louder mode than the app suits, follow them in ordinary screens, keep serious moments calm and explain why.

## 1b. Check the market by looking

Search text and lists of "trending palettes" are weak evidence. Look at the work itself, with a browser and screenshots if available. Use the current year.

| Where | What it is good for | Watch out |
|---|---|---|
| Dribbble | Current screen styling, color and motion | Often concepts, not proven products |
| Behance | Full case studies and reasoning | Popular is not the same as usable |
| Awwwards | Type, storytelling and web motion | Sites, not apps; often heavy |
| Mobbin or app stores | Real, shipped apps and flows | Some need an account |
| Local competitors | Colors and habits users already know | Never copy their screens |

Look at about 10 to 20 designs, then write in `research`:

- **Common:** what most of them do. This is what to avoid.
- **Standing out:** what the memorable ones do differently.
- **Missing:** something useful or true to these users that nobody shows. Build the main idea on this.

Link the pages and date the check. Separate what you saw from what you assume. Never copy a layout, illustration or character from a design you viewed. If a site blocks access, say so, leave it and use the others. Without web access, say the work is not market-checked.

## 2. Record the old design

For a redesign, get the current screen as HTML or a screenshot. Save it unchanged as `screens/before.html`; for a screenshot, embed the image as a data URI at 390 px wide. List what works and must stay, what confuses people and what looks dated. Keep features and content unless the user agrees to change them.

For a new app there is no old design. Use a plain wireframe as `before.html` and call it a wireframe in the reply and in `app.label`.

## 3. Create at least three real alternatives

Each version must fit the design mode and rest on a different idea about what matters most. A recolor is not a version. Useful angles: answer the main question first, start with the main action, tell the story behind the data, put people first, or reduce to one step at a time.

For each, commit to layout, type, component shape and one signature detail drawn from the subject. Swap test: if it would suit a bank and a pet app equally, rethink it. Avoid defaults nobody chose: purple gradients, glass everywhere, identical cards, emoji icons, three equal stat boxes. Learn patterns from references, but don't copy their branding or content.

Record why each version helps and its honest trade-off.

## 4. Build the screens

Copy the structure of `assets/example/`. One HTML body fragment per version goes in `screens/`, with shared rules in `screens/base.css`.

- No `<html>` or `<head>` tags, scripts or remote images in version files.
- Colors come only from `--bg --surface --text --muted --accent --onAccent --tint --line`, plus `--hero --onHero` for the big color field and `--pop --pop2` for pictures and highlights. Never put small text on `--pop` or `--pop2`.
- **Type is fluid.** Keep the example's `base.css` setup and never fix a font size in px.
  - Root size: `calc(var(--scale)*clamp(93.75%, 65% + 1.43vw, 118.75%))`, about 15 px at 320, 16 px at 390 and 19 px on a tablet. Percentages keep the reader's own text setting working.
  - Large type grows faster than body text: use `--display`, `--title` and `--sub`, each a `clamp()` that mixes `rem` and `vw`. Never use `vw` alone, because it ignores zoom.
  - Give big numbers class `fit` and set `--n` to their character count and `--w` to the share of the width they may use, so that ৳1,25,000 shrinks instead of breaking. Set `--n` from the real value in the finished app.
  - Bangla needs more line height than English: about 1.45 for body and 1.2 for headlines.
  - Text inside an SVG scales with the drawing. Correct it with media queries so it stays 12 px or larger.
  - Pictures, icons beside text, padding and rings scale with the type. Body lines stay under about 70 characters on wide screens.
  - Words and numbers must never split across lines. Let the row wrap or stack instead. The checker reports splits.
- Tap targets are at least 48 px.
- Give translatable text `data-bn="..."` on an element that contains only text. If there is no Bangla, set `"noBangla": true` on the version.
- Mark intentional sideways scrollers with `data-scroll`.
- Use realistic text of uneven length. Totals must add up. Label made-up data.

## 5. Offer palettes

Pick colors only after choosing the mode in step 1a and checking the market in step 1b. Match how loud they are to the energy level. Don't choose them from memory or reuse the example's palettes for another app.

1. Take colors from the product's own world: its photos, places and materials.
2. Take the energy of current work, not another brand's exact set.
3. List the brand colors of direct competitors, local ones first, in `avoid`. The studio and checker flag a main color that looks too close. In Bangladesh, for example, bKash pink and Nagad orange already mean those wallets.

Then write 4 to 6 palettes, each with light and dark values, a plain name and a one-line `why`.

- One vivid main color fills a large area. Add two partners from clearly different hues, not lighter tints of the first.
- Boring test: remove the text. If the color blocks could belong to any template, or the palette is one hue plus beige or grey, start again.
- Make palettes differ in mood: loud, dark-first, playful, confident, rich. Include one very high-contrast choice.
- Let a serious subject be calmer, but still distinct. Status colors must stay clear.
- Pick from subject, market, setting and readability, never from gender.

## 5b. Add images and motion that belong to the app

Write `art` and `motion` for every version: what it shows and what job it does.

**Photos.** Use them when real life makes the message stronger: places, food, homes, shops, travel. Source order: the user's own photos, then Pexels, Unsplash or another library whose license allows the use. Read the current license page.

- Search for the real place and people, not a generic office. Prefer photos without recognizable faces.
- Save the file in `photos/`, crop it to the size needed, keep it under about 120 KB, and place it with `{{img:photos/name.jpg}}`. The build script embeds it.
- Record photographer, page link and source in `credits`. The studio shows them.
- Text never sits directly on a busy photo. Fade the photo into `--hero` and put the text there.
- Don't suggest that a person in a photo endorses the product.
- If downloading is not possible, name the exact photo page and ask the user to attach it. Never pretend that a photo was added.

**Drawings.** Use original SVG in palette colors for money, habits, learning and empty states. Never use known characters or another brand's art. Give each image an accurate description, or an empty `alt` if decorative. Put class `art` on large pictures so they can be switched off.

**Motion.** Each animation must confirm an action, show where something came from, or guide the eye to the main point. Use CSS only in version files.

- Feedback takes about 100 to 200 ms, element changes 200 to 400 ms, and one opening scene up to 2 seconds. Then everything rests.
- Offer three kinds across the versions, each with a job:
  - **Scene motion:** a photo settles, a sheet slides in, digits roll up.
  - **Component animation:** controls react to a tap. Selected chips pop, pictures swap, a button changes to a saved state with undo. In version files, use real radio buttons and checkboxes with `:checked` and `:has()`, so that they work without scripts.
  - **Motion graphics:** data tells its story, such as a line drawn to today while a drawing travels along it. The final frame must be an accurate chart.
- One signature animation per screen; a photo may drift for up to 5 seconds. Move only `transform` and `opacity`. No endless loops or flashing.
- Keep money, health and error moments calm. Never delay a task.
- `base.css` must include the example's `.still`, `.lite` and reduced-motion rules. The screen must make sense with both switched off.

Inspect every drawing for unintended symbols, wrong anatomy and cultural or religious meaning.

## 6. Build and check the studio

Write `studio.json` like the example; `fits` lists the profile codes that a version or palette suits. Then:

```bash
python3 scripts/build_studio.py PROJECT
python3 scripts/check_studio.py PROJECT/studio.html
```

The check covers every version at every language, text size and width, every palette in both themes, and every user profile. If Playwright is missing, run `pip install playwright` and `playwright install chromium`.

Also look with your own eyes. `python3 scripts/shoot.py PROJECT/screens PROJECT/shots` is for standalone pages; version files need the studio, so screenshot each version there. Look in this order, before consulting the code:

1. Blur or squint: what stands out first? Is it the screen's one job?
2. Phone view: is the purpose clear in three seconds?
3. Whole page: rhythm, alignment, awkward gaps
4. Large text, Bangla, dark theme, 320 px, tablet width, motion off and fewer images
5. Animation: look at a frame near the start, the middle and the end
6. Charts: are bar lengths truly in proportion?

Score hierarchy, spacing, type, color, consistency, usability and character from 1 to 5. Write problems as: what I see, why it hurts the person, the change. Fix causes in this order: purpose, layout, hierarchy, spacing, type, color, decoration. If hierarchy or character scores 2 or lower, redesign the layout. Do at least two rounds and stop at 4 or more everywhere, or after four rounds.

## 7. Hand over

Give the user the studio as one HTML page. Say which version you recommend for their profile and why, in two sentences. Tell them they can switch versions, palettes, images, motion and users, then press Copy prompt and paste it into the chat.

Automatic checks find unreadable, cut-off or tiny things. They don't prove that a design is attractive or that real users will like it, so say what is unchecked and invite a reaction.

## 8. Continue from a pasted prompt

Follow its Task line:

- **Build:** finish that version with the given colors, both themes, working controls, and empty, loading and error states.
- **Refine:** keep the idea, fix the listed problems and rebuild the studio with the previous version as `before.html`.
- **3 new versions:** make three new ideas and keep the chosen one in the studio for comparison.
- **Other screens:** list the screens and flow first, then extend the same style.

Apply the listed rules in order. When a pasted choice breaks a safety or readability rule, make the smallest fix and tell the user.
