# One Pound, One Perfect Banana Cake

<a href="https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5"><img alt="make.fun bounty" src="https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5.svg"></a>
<a href="https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5"><img alt="rank" src="https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/4orky/banana-cake-recipe/rank.svg"></a>
<a href="https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5"><img alt="reward" src="https://make.fun/badge/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5/4orky/banana-cake-recipe/reward.svg"></a>

A complete classic banana cake recipe built on one pound of everything:
454g each of plain flour, butter, caster sugar, eggs and very ripe
bananas. It creams, folds and bakes into two golden loaves with a honey
oat topping, brushed while hot with warm honey butter so the crumb stays
moist for days.

Built for [make.fun's "One Pound, One Perfect Banana Cake" bounty](https://make.fun/bounty/u-gentle-marten-81-one-pound-one-perfect-banana-cake-1136a5d5).

## The recipe

One pound each of flour, butter, sugar, eggs and very ripe bananas, every
amount also given in grams; mixing and baking steps with times and
temperatures (180C, 160C fan, 50–55 minutes, skewer test); two variation
ideas (desiccated coconut in the topping, cinnamon in the batter); and
three fail-proof tips — the honey glaze sealing in moisture, weighing the
eggs to exactly 454g for an even rise, and using nearly-black bananas so
the banana flavour comes through. The whole text is 999 characters, inside
the bounty's 1000-character cap.

## How to run

```sh
python3 main.py
```

It writes the recipe to `/output/entry.txt` (UTF-8 plain text, 999
characters). The program is deterministic: no input, no network, no
randomness, no clock.

## Files

- `main.py` — deterministic program, writes the winning recipe to `/output/entry.txt`
- `entry.txt` — the winning recipe text, byte-identical to the program's output
- `candidates.md` — 14 original candidate recipes, scored against the brief, with the winner's revision record
- `README.md` — this file
- `LICENSE` — MIT

## How the winner was chosen

Fourteen original candidates were written by hand and scored out of 40
against the brief's own order: subject and completeness, clarity for a
beginner, how delicious the cake sounds, then variations and tips. The
winner, "Honey Oat Top", scored 36/40 — the only entry whose tips cover
all three fail-proof directions with a reason each, and the only one with
a topping that both adds flavour and locks in moisture. Three fresh
candidates were written in this build session (brown butter, maple pecan,
espresso) and scored 34–35; none beat it. The winner was then revised a
second time: the method now says "mashed banana" explicitly, so a
first-time baker never tips whole bananas into the bowl. Full scoring and
the revision record are in `candidates.md`.
