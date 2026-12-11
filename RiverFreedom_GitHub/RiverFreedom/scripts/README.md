# Running the reconstructed scripts

Use ArcGIS Pro's Python command prompt (ArcPy installed). From the repository root:

```powershell
python scripts/basin_statistics.py --ffr "D:\data\source.gdb\FFR_river_network_v1" --basin "D:\project\work.gdb\Danube_Basin" --barriers "D:\data\source.gdb\GDW" --gdb "D:\project\work.gdb" --name Danube --out results/generated
python scripts/danube_network.py --rivers "D:\data\HydroRIVERS_v10.gdb\HydroRIVERS_v10" --barriers "D:\project\work.gdb\Danube_Barriers_All" --out results/generated
python scripts/priority_layers.py --rivers "D:\project\work.gdb\Danube_HydroRIVERS_Full" --barriers "D:\project\work.gdb\Danube_Barriers_All" --ranking results/generated/Danube_Restoration_Ranking.csv --gdb "D:\project\work.gdb"
```

Paths are examples; use actual feature class paths. Repeat basin statistics for all four basins. The network script filters MAIN_RIV on the input (global or already extracted). For priority layers, use the full extracted Danube feature class. Scripts deliberately fail if output feature classes already exist. No original raw data are modified. The graph core and synthetic tests require only NetworkX; run `python -m unittest discover -s tests` from repository root. The ArcPy portions need local ArcGIS and are untested here. Outputs are reconstructed, not a guarantee of byte-identical results.
