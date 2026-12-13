# Design notes

## Direction

White cards with rounded corners group the filters and charts on a pale blue-gray page. The selected
country uses dark ink in the ranking and scatter plot. Blue accents mark interactive controls.
Page, card and control styles live in `dashboard/assets/style.css`. Chart colours live in
`dashboard/config.py`.

| Token | Value | Use |
|---|---|---|
| Page | `#F2F5F9` | Page background |
| Surface | `#FFFFFF` | Cards and charts |
| Border | `#DCE4ED` | Card edges |
| Ink | `#192B40` | Text, selected country |
| Neutral bar | `#9AADC3` | Unselected ranking bars |

Type: Barlow throughout, with Barlow Semi Condensed for the headline. Fonts load from Google Fonts, so
without a connection the page falls back to Helvetica or Arial. To demo offline, save the font files in
`dashboard/assets/`.

## Layout

```
 headline sentence about the selected country
 filters and shared source legend
┌─────────┬──────────────────────────────┐
│ ranking │ mix over time                │
│ (scroll,│                              │
│ picks   ├───────────────┬──────────────┤
│ country)│ scatter       │ seasonal     │
└─────────┴───────────────┴──────────────┘
```

Reading order runs from choosing a country, to its story, to how it compares. Below 1000px wide the
panels stack.

## Colour

These results come from the original palette check on the previous `#F8FAF7` chart background.
The source and continent colours still use the same hex values.

| Palette | Test | Worst colour-blind ΔE | Worst normal-vision ΔE | Result |
|---|---|---|---|---|
| 8 sources | Adjacent pairs | 19.4 | 20.9 | Passes. Three light colours (gas, wind, solar) are under 3:1 contrast with the surface |
| 6 continents | All pairs | 7.9 | 19.9 | Inside the 6 to 8 band, which requires a second encoding, so each continent also has its own marker shape |

The continent palette was selected by searching candidate hues. Its final marker assignment is what makes
it acceptable, so keep colour and shape together when editing.

## Known gaps

- No dark mode.
- No table view. The ranking shows every value directly, but values in the other charts can only be read
  from tooltips, including the light source colours that need this relief.
- V4 has no direct line labels. The shared legend identifies the lines.
