# The Product Photo Prompt Formula

[![make.fun](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![rank](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/calebakinjomo/product-photo-prompt-formula/rank.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)
[![reward](https://make.fun/badge/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b/calebakinjomo/product-photo-prompt-formula/reward.svg)](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b)

Entry for the [make.fun bounty "The Product Photo Prompt Formula"](https://make.fun/bounty/u-namduong-dev1809-the-product-photo-prompt-formula-2bd07c9b): one reusable fill-in prompt formula plus one filled example that turns any small product into a studio-quality e-commerce photo — all under 120 words.

## The formula

`main.py` writes a single line to `/output/entry.txt`:

> FORMULA: Studio e-commerce photo: [PRODUCT], [COLOUR] [MATERIAL], centred on [SURFACE] against [BACKGROUND], [LIGHTING], soft shadow beneath, [ANGLE], [LENS], shallow depth of field, [STYLE], [PROP], sharp, true colour, no text. EXAMPLE: Studio e-commerce photo: sage ceramic mug, soft-green matte stoneware, centred on pale oak against a warm-white seamless backdrop, soft diffused window light from the left, soft shadow beneath, 45° three-quarter angle, 85mm lens, shallow depth of field, minimal Scandinavian style, eucalyptus sprig beside it, sharp, true colour, no text.

Every photographic decision is a slot — lighting, background, camera angle, lens and style, plus surface, colour, material and prop — so a seller swaps one or two words and the formula fits their product. The filled example (a sage ceramic mug) resolves every slot into a scene that could actually be shot.

## How to use it

1. Copy the FORMULA line into any AI image tool.
2. Replace `[PRODUCT]`, `[COLOUR]`, `[MATERIAL]`, `[SURFACE]`, `[BACKGROUND]`, `[LIGHTING]`, `[ANGLE]`, `[LENS]`, `[STYLE]` and `[PROP]` with your product's details — one or two word swaps, nothing else rewritten.
3. Keep the fixed defaults (soft shadow, shallow depth of field, sharp, true colour, no text) as they are; they are what make the shot read as a studio photo.

## Run

```sh
python3 main.py   # writes /output/entry.txt (one line, 79 words, 576 chars)
```

Deterministic: no network, no randomness. The entry is written atomically and left world-readable (`0644`) so the grader can read it.
