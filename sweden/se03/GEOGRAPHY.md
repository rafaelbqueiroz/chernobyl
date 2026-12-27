# SE03 · Heby and the 1985 population crosswalk

27 December 2026 · [Reconstructed county estimates](aligned.csv) · [Code and input hashes](geography.py)

Statistics Sweden [documents](https://www.scb.se/contentassets/6a74a52b28994e2bbe23dcdd6754987c/kommunandringar_20230829.pdf) the transfer of Heby from Västmanland to Uppsala on 1 January 2007. The [SE01 rate checks](../PLAN.md) independently support assigning Heby to 03. Follow the Swedish change notice over the reversed English table note.

The [published municipal extract](../se02/environment/README.md) has one discordant prefix, 0331 assigned to 19. Preserve that source field. Assign the complete 1985 Heby stock of 13,088 residents and its 31.384 kBq/m² coefficient to 03 in the derived matrix. Use [SCB TAB638](https://www.statistikdatabasen.scb.se/pxweb/en/ssd/START__BE__BE0101__BE0101A/BefolkningNy/) BE0101N1, year-end 1985, all residents. Request 290 municipality codes, then 21 county codes plus Sweden separately. All 21 original sums match the county table before transfer. The adjusted sums match the same boundary convention as SE01. Both totals equal 8,358,139.

| County | Original population | Aligned population | Population-weighted Cs-137 (kBq/m²) |
|---|---:|---:|---:|
| Uppsala (03) | 251,852 | 264,940 | 16.245412 |
| Västmanland (19) | 254,761 | 241,673 | 7.482779 |

For each county sum municipal population times the municipal coefficient and divide by aligned population. Six later municipalities lack separate 1985 counts. Their residents are already in their historical parents. Bound the combined allocation with the minimum and maximum coefficients among each parent and its successors. The groups are Södertälje/Nykvarn, Uppsala/Knivsta, Nyköping/Gnesta/Trosa, Borås/Bollebygd and Örebro/Lekeberg. Uppsala and Knivsta both have 13.557, so this split adds no uncertainty. Counties 01, 04, 14 and 18 have nonzero ranges. None crosses the selected thresholds. Bounds address these splits alone. They are neither confidence intervals nor guarantees about all boundary changes.

This resolves Heby for a new population-weighted proxy. The published county weighting remains unknown. Västmanland falls below 10 under the reconstruction. Retain the planned exclusion of 03 and 19 and the published categories for the primary simulation. No revision of the original tables, transfer of cases or claim of perfect individual alignment. A year-end stock is a weighting reference. Epidemiological person-time still uses adjacent year-end averages. Later numerator geography remains unverified.

## Rebuild separately

Run from this directory. The [source and reuse notes](../se02/environment/README.md) apply. The municipal table remains local. SCB [open data terms](https://www.scb.se/vara-tjanster/oppna-data) apply to population counts. Original SCB extracts were accessed 27 December 2026. The code checks file hashes before processing. Source revisions require review.

```sh
d=$(mktemp -d)
curl -fLsS 'https://www.diva-portal.org/smash/get/diva2:1917037/FULLTEXT01.pdf' -o "$d/source.pdf"
python ../se02/environment/extract.py "$d/source.pdf" "$d"
python geography.py "$d"
```
