# Where Rivers Lose Their Freedom

**Global river connectivity and graph-based restoration scenarios in the Danube**

Melanie van Enter · December 2026

[![Final A2 landscape poster](assets/poster-final-2026.webp)](assets/poster-final-2026.webp)

## Interactive web application

[Open RiverFreedom web app](https://mvanenter.github.io/RiverFreedom/) (requires GitHub Pages deployment). Explore basin comparisons, all 542 restoration scenarios, and a connectivity simulator. The optional viewer supports local WGS84 GeoJSON layers.

[Web app documentation and GIS export instructions](docs/WEB_APP.md) · [Application source](index.html)

## Research question
How does river connectivity vary across major drainage basins, and where could restoring passage yield the greatest structural connectivity gains in the Danube?

This independent portfolio project combines ArcGIS Pro cartography, hydrological spatial analysis, ArcPy and NetworkX. Four basins provide comparative context; the Danube is the focus of original graph modelling.

## Findings
| Basin | Recorded barriers | Assessed river km | Free-flowing share | Weighted CSI |
|---|---:|---:|---:|---:|
| Amazon | 164 | 1,028,781 | 98.51% | 99.83 |
| Mekong | 426 | 116,693 | 86.12% | 97.28 |
| Nile | 68 | 156,190 | 88.40% | 97.10 |
| Danube | 619 | 90,045 | 66.47% | 93.00 |

The Danube model comprised 42,994 reaches and 197,883.76 km of river. Of 619 recorded barriers, 601 eligible records represented 542 affected reaches. Under an assumed zero-passability scenario, the graph separated into 543 components. DCI fell from the hypothetical barrier-free reference of 100 to 8.5932. The highest-ranked restoration scenario increased DCI by 0.9797 points to 9.5729 (11.4% relative improvement).

The 2019 CSI and the structural DCI are distinct metrics and use different river populations. Rankings are hypothetical structural gains, not recommendations for dam removal. Minor rounding differences in the poster are documented in the results files.

## Phase 2 — Model sensitivity and cumulative restoration

Phase 1 establishes a transparent structural connectivity reference experiment. The next phase will investigate how robust the restoration rankings are to modelling assumptions and how connectivity changes when multiple barriers are restored sequentially.

Planned extensions:

- **Barrier placement sensitivity:** compare hypothetical positions at 10%, 50% and 90% along each affected reach, measured upstream to downstream; assess changes in DCI, rank correlations and top-ten overlap. Validate selected barrier-to-reach matches and use observed positions where reliable.
- **Multiple barriers per reach:** represent distinct barriers as separate cuts where reliable along-reach locations are available, rather than treating all barriers on one reach as a single obstruction.
- **Partial passability:** extend DCI to use path-wise passage probabilities, testing illustrative passabilities of 0%, 25%, 50%, 75% and 100%. These are sensitivity assumptions, not observed fish passage rates; direction-dependent passage can be explored where data support it.
- **Cumulative restoration:** iteratively select the greatest marginal DCI improvement, reconnect that reach and recompute the remaining rankings. Compare the cumulative gains after 1, 5, 10, 25, 50 and 100 reconnections with a fixed initial ranking. This greedy experiment is not a guarantee of a globally optimal solution and does not incorporate financial or ecological costs.
- **Additional diagnostics:** examine component-size distributions, mainstem connectivity with an explicitly defined network, and the sensitivity of cross-basin comparisons to discharge or stream order. Spatially verify selected known barriers where source data permit.

The intended outcome is a more informative assessment of structural connectivity uncertainty and restoration trade-offs, with potential extensions to the interactive web application. These analyses are **planned, not completed**; no Phase 2 results are reported yet. The current zero-passability DCI of 8.5932 is a model scenario, not a measurement of actual ecological connectivity. Even the best single-reach reconnection leaves modelled DCI at 9.5729 out of 100.

## Repository guide
- [Detailed construction walkthrough](docs/ARCGIS_WORKFLOW.md)
- [Methodology and rationale](docs/METHODOLOGY.md)
- [Data and citations](docs/DATA.md)
- [Limitations and validation](docs/LIMITATIONS.md)
- [Scripts and run instructions](scripts/README.md)
- [Reported results](results/)
- [Complete 542-scenario ranking CSV](results/Danube_Restoration_Ranking.csv)

## Reproduce
ArcGIS Pro 3.5.3 Basic, ArcPy and NetworkX 3.4.2 were used locally. Download source datasets separately; prepare inputs using the walkthrough, then execute the scripts using the ArcGIS Pro Python environment. Scripts are consolidated reconstructions of the interactive workflow, not a verbatim execution history. The original data were not supplied to the repository, so full reproduction requires local inputs. Synthetic graph tests can be run independently.

## Credits
Analysis and cartography: Melanie van Enter. AI assistance was used for coding, documentation and design assets. Data: HydroSHEDS, Grill et al. (2019), Global Dam Watch v1.0 (2024), Natural Earth. Raw third-party datasets and the local ArcGIS project are not redistributed. See provider terms.
