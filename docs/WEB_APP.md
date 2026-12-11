# Interactive RiverFreedom web app

The browser application is at the repository root: `index.html`. It uses static HTML, CSS, and JavaScript; no server-side Python, ArcGIS Online account, paid API or build system is needed. The optional geographic viewer uses Leaflet 1.9.4 and OpenStreetMap tiles from external services.

## Run it

- GitHub Pages: Settings → Pages → Build and deployment → Deploy from a branch → main → / (root) → Save. The expected project site address is https://mvanenter.github.io/RiverFreedom/ after Pages deployment completes.
- Local development: clone/download this repository, open a terminal in the root, run `python -m http.server 8000`, and browse to http://localhost:8000/. A local HTTP server is needed for the ranking CSV fetch; simply double-clicking index.html may block that request.

## Features and provenance

- Global and basin map artwork is cropped from the original poster, not a georeferenced or navigable map layer.
- Basin figures are embedded from results/basin_metrics.csv and results/basin_reported.csv. If those inputs change, update the embedded values as well.
- The restoration table reads results/Danube_Restoration_Ranking.csv directly; all 542 independent scenarios can be searched, filtered, sorted and inspected.
- The selected scenario reports the two component lengths, merged length, baseline and restored DCI and relative gain. No geographic coordinates are inferred from IDs.
- The barrier slider is an illustrative 100 km network with one completely impassable barrier. It is not a rerun of the Danube graph.
- The optional GIS viewer accepts local GeoJSON features without uploading the files. Leaflet and basemap requests use the internet. The original geometries are not published in this repository.

## Add real spatial layers from ArcGIS Pro

Export small, appropriate display datasets from the existing project. Recommended layers:

| Layer | Purpose |
|---|---|
| Danube_Basin | Basin boundary |
| Danube_Top10_Restoration | 11 original barrier points for ten ranked scenarios |
| Danube_Restoration_Priority | 542 ranked river reaches |
| Danube_Rivers_Display | Published river connectivity classes for context |

1. Clear active selections unless intentionally exporting a subset.
2. Run **Features To JSON** in ArcGIS Pro. Set the input layer, choose an output filename ending in .geojson, select **Output to GeoJSON**, and select **Project to WGS84**. Use the correct geographic transformation when required.
3. Keep file sizes modest: the viewer currently limits each selected file to 25 MB. Avoid exporting the entire 8.5 million-reach world network. If a file is too large, use the display-filtered layer or a smaller subset.
4. Open the app, navigate to GIS layers, select your GeoJSON files, and click features to inspect available IDs, rank, DCI gain or connectivity class. The viewer zooms to the loaded geometries.
5. Check coordinates, field names, attribution, and dataset licences before sharing geometry files publicly.

Alternatively, use the optional script in scripts/export_web_layers.py from the ArcGIS Pro Python environment. It exports the four existing layers from the named map to a local folder and does not publish them.

## Limitations

The model is a simplified structural connectivity experiment, with midpoint obstruction, zero passability and grouping of barriers per reach. Individual gains must not be added to estimate simultaneous restoration. The 2019 CSI and structural DCI are not comparable metrics. The existing poster is the visual reference; the web app does not georeference its artwork. See METHODOLOGY.md and LIMITATIONS.md for detail.
