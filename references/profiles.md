# Handling mixed and conflicting users

The studio turns a profile into rules that add together, so no separate design is needed for each combination. When rules pull apart, the earlier one wins:

1. **Safety:** children, money, health, privacy, shared phones
2. **Access:** eyesight, tap size, reading level, sunlight
3. **Clarity:** the main job for this kind of app
4. **Local fit:** language, currency, formats, payment habits
5. **Style:** mood and trend

| Conflict | Decision |
|---|---|
| Children and adults | Separate child and adult modes |
| Teens and people over 65 | One simple layout; extra tools behind a labeled button |
| Bangladesh and global | Separate settings for language, currency and region |
| Dense work app and low vision | Keep the information, but let rows grow and stack |
| Shared phone and quick access | Quick entry stays open; history and amounts are locked |
| Animation and low vision or older users | Motion off by default; the still screen says the same thing |
| Rich images and slow internet | Small vector pictures; load photos after the content |
| Outdoor use and dark theme | Start light; keep dark as a choice |
| Strong brand color and poor contrast | Use it for decoration; use a darker or lighter shade for text and buttons |
| Women or men as the main audience | Study their needs and safety; don't choose colors or features by stereotype |

Profile assumptions are starting points, not facts about a person. Recommend testing with a few real users from the target group. Laws on children's data, health and payments differ by country, so tell the user to verify them before launch.

To add a rule, edit `rulesFor` in `assets/studio-template.html`, then run `check_studio.py`.
