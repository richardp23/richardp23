# Designing the Queensboro profile

![The current Queensboro banner](../assets/banner.webp)

The starting point was a view from Queens, where I’m from. The bridge gives the profile a sense of place while the first paragraph explains the engineering. The sky fades into the navy behind the name. Everything below the banner uses GitHub’s own typography and layout.

## How the design evolved

1. **Find a personal image.** We compared [a workspace](studies/A.svg), [technical symbols](studies/B.svg), [a typographic treatment](studies/C.svg) and [New York](studies/D.svg). Each had a separate phone composition. New York won because it still felt personal without a list of skills.
2. **Choose the viewpoint.** We tried [architectural Midtown](studies/scene1.png), [Midtown with a stronger sunset](studies/scene2.png) and [the Queensboro Bridge](studies/scene3.png). [D4](scene4.png) combines the bridge perspective with quieter silhouettes and fewer lights. The small boat and broken reflections help establish scale. The bridge is a stylized cantilever, with simplified bracing.
3. **Separate type from art.** We used AI-assisted illustration for the skyline studies, then composed the lettering independently. The [study prompts](studies/prompts.txt) and [D4 art direction](studies/D4-prompt.txt) document the process. The saved PNGs are the source of truth. Generating from the same prompts again will give different results.
4. **Compare names at profile size.** The [type specimen](studies/specimen.png) puts five serifs beside the same subtitle. [The finalist comparison](studies/comparison.png) records an earlier Lora pass. The current name uses Cormorant Garamond 500 in ivory `#FFFAEE`. The subtitle uses Inter 550 in amber `#FFBA56`. Both sit over navy `#101E38`.
5. **Soften the join.** In the [early desktop](studies/before.webp) and [phone](studies/before-mobile.webp) exports the sky began abruptly. The first blend softened that edge, but the sunset still brightened quickly around the first buildings. The final pass spreads the sky colors farther sideways beneath the sharp skyline. A gradual mask brings the buildings into view while a separate navy gradient keeps the text legible.

### How the fade works

The same illustration appears twice. The lower copy carries the atmosphere. The upper copy preserves the architecture, boat and reflections. In [build.cjs](build.cjs), the SVG Gaussian blur on the lower copy uses 4.4% of the canvas width horizontally and 1.264% vertically. This spreads the sunset along the horizon while keeping the sky and river distinct. The lettering sits above both layers.

In [blend.css](blend.css), the sharp layer fades in over the first 22% of its own width. The navy overlay fades across 33–70% of the desktop canvas and 43–73% on [mobile](../assets/mobile.webp). The extra stops ease the change in brightness. The phone layout holds the navy longer to protect the two-line subtitle.

## Rebuild the published images

Run these commands from this directory using Node 22, npm and an installed Microsoft Edge browser. The build uses Playwright Core to lay out the composition locally and Sharp to encode lossless WebP. GitHub only needs the exported assets.

```sh
npm ci
npm run build
node check.cjs
```

For Chrome set `BROWSER_CHANNEL=chrome` in your shell, or set `BROWSER_PATH` to a Chromium executable. Browser versions may rasterize edges slightly differently. The build overwrites [desktop](../assets/banner.webp) at 2400 × 560 and [mobile](../assets/mobile.webp) at 960 × 224. Review the diff before committing.

## Extend the design

- **Blend** — Adjust the navy stops first. Check the gap between the period in Jr. and the first rooftops at profile size and enlarged. If a second bright spot appears, shift the lower copy farther right using the negative right offset on `.extension`. Keep the sharp layer anchored and check the phone crop separately.
- **Artwork** — Replace `scene4.png` with a 2:1 illustration. Keep the strongest landmark toward the right. Check the right-aligned crop on phones. The original earlier scenes are in [studies](studies/).
- **Lettering** — Edit the strings, sizes or tracking in [lettering.py](lettering.py). The shared 1200 × 280 coordinate system has different baselines for desktop and phone. With Python and uv installed, run the following from this directory.

```sh
uv run --with fonttools --with uharfbuzz python lettering.py
npm run build
node check.cjs
```

[kit.py](kit.py) shapes the fonts with HarfBuzz and converts the glyphs to SVG paths. The two path fragments in `letters0.txt` and `letters1.txt` are checked in so a normal build needs no Python. The script also refreshes [the editable specimen](studies/specimen.svg). The PNG comparisons are historical snapshots. The [fonts](fonts/) include their SIL Open Font Licenses. If replacing a font under the same filename, clear its ignored weight cache first.

To revisit the original A–D layouts, run `uv run --with fonttools --with uharfbuzz python concepts.py`. This overwrites the eight study SVGs only.

## Maintain the profile

Use native GitHub disclosures for optional detail. Keep the project link outside the disclosure so readers can open the repository directly. Give each summary a short description of the problem the project solves. Leave blank lines around the Markdown inside the disclosure.

```md
**[Project name](https://github.com/owner/repository)**
<details>
<summary>What the project does</summary>

Describe the approach and your own contribution here.

</details>
```

Keep the main research finding, output differences, teaching scale and leadership roles visible. Leave out the `open` attribute so each section starts collapsed on desktop and mobile. Test each summary in both states and check that the text wraps at phone width.

The [profile README](../README.md) uses a picture element with a 700 px breakpoint. Keep the fallback image and descriptive alt text. The [local badges](../assets/) are static SVGs, including Shields.io badges with Simple Icons marks. Add a badge only for tools used in substantive work. Keep it around 20 px high, include a text label, and put it beside related tools. Avoid external runtime dependencies.

Keep project descriptions specific about individual contributions, collaboration and forks. Separate professional capabilities from independent results. Check measurements against the linked research release and keep private evidence out of the repository.

## Review before publishing

- Run `node check.cjs` to decode the local badges and test banner selection, dimensions, alt text and asset overflow at 320, 390, 700, 701 and 1440 px. This checks the image markup in isolation.
- Inspect the complete rendered README in GitHub light and dark modes at desktop and phone sizes. Check the period after Jr., the amber subtitle, the fade into the skyline, badge wrapping and table width.
- Verify public links while signed out. Inspect the staged file list for local paths, private records, third-party reference images and dependency folders.
- Keep review screenshots and experiments out of the profile body. Update this guide when the production workflow changes.

