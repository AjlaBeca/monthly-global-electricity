# Design notes

## Direction

The page borrows the pale green enamel of power-station control panels, with each chart mounted on it
like a recorder. The headline sentence carries the personality, and everything else stays quiet. Selection
is shown in dark ink, not an accent colour, so it never competes with the source colours.

| Token | Value | Use |
|---|---|---|
| Enamel | `#CFDAD3` | Page |
| Enamel deep | `#B7C6BD` | Panel edges, slider rail |
| Surface | `#F8FAF7` | Charts |
| Ink | `#17313A` | Text, selected country |
| Neutral bar | `#9DB0A6` | Unselected ranking bars |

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

Colours live in `dashboard/config.py`. These results come from the dataviz palette validator on the
`#F8FAF7` surface, in light mode. Re-run it after editing a palette.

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
