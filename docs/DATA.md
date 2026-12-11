# Data sources and provenance

| Dataset | Role | Source |
|---|---|---|
| HydroRIVERS v1.0 | Complete directed network, reach IDs, lengths | https://www.hydrosheds.org/products/hydrorivers |
| HydroBASINS level 03 v1c | Basin boundaries | https://www.hydrosheds.org/products/hydrobasins |
| Free-flowing rivers (2019) | Reach-level CSI, CSI_FF2 and INC | https://www.hydrosheds.org/products/free-flowing-rivers |
| Global Dam Watch v1.0 (2024) | Barrier points and river IDs | https://www.globaldamwatch.org/ |
| Natural Earth 1:50m | Land, countries and grayscale relief | https://www.naturalearthdata.com/downloads/ |

Original assessment: Grill, G. et al. (2019). Mapping the world's free-flowing rivers. Nature 569, 215–221. https://doi.org/10.1038/s41586-019-1111-9

DCI concept: Côté, D., Kehler, D.G., Bourne, C., and Wiersma, Y.F. (2009). A new measure of longitudinal connectivity for stream networks. Landscape Ecology 24, 101–113. https://doi.org/10.1007/s10980-008-9283-y

Local archive names included `7688801.zip` (FFR network), `HydroRIVERS_v10.gdb`, `Global Dam Watch v1.0`, regional HydroBASINS archives, `GRAY_50M_SR` and Natural Earth land/country shapefiles. Check versions and accompanying data dictionaries. No raw source files or local paths are published. The poster uses an AI-generated scenic background and custom icons; maps are based on GIS datasets.

Fields: FFR `INC`, `CSI`, `CSI_FF2`, `DIS_AV_CMS`; HydroRIVERS `HYRIV_ID`, `NEXT_DOWN`, `MAIN_RIV`, `LENGTH_KM`, `UPLAND_SKM`, `ORD_STRA`; GDW `GDW_ID`, `HYRIV_ID`, `INSTREAM`, `TIMELINE`, `REM_YEAR`, `DAM_TYPE`. Confirm sentinel values against provider metadata before applying to other releases.
