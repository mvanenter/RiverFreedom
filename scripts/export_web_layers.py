"""Export existing display layers to local WGS84 GeoJSON for the web viewer.
Run inside ArcGIS Pro Python window, e.g.
exec(open(r"C:\\path\\to\\export_web_layers.py", encoding="utf-8").read())
Adjust MAP_NAME and OUTPUT_DIR before running.
"""
from pathlib import Path
import arcpy

MAP_NAME = "Danube_Network_Analysis"
OUTPUT_DIR = Path.home() / "RiverFreedom_web_layers"
LAYER_NAMES = [
    "Danube_Basin",
    "Danube_Top10_Restoration",
    "Danube_Restoration_Priority",
    "Danube_Rivers_Display",
]

def main():
    aprx = arcpy.mp.ArcGISProject("CURRENT")
    maps = aprx.listMaps(MAP_NAME)
    if len(maps) != 1:
        raise ValueError("Expected one map named " + MAP_NAME)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    for name in LAYER_NAMES:
        matches = [lyr for lyr in maps[0].listLayers() if lyr.name == name and lyr.isFeatureLayer]
        if len(matches) != 1:
            print("Skipped (missing or ambiguous):", name)
            continue
        layer = matches[0]
        if layer.getSelectionSet():
            raise ValueError("Clear active selection on " + name + " before export.")
        out = OUTPUT_DIR / (name + ".geojson")
        if out.exists():
            print("Skipped existing file:", out)
            continue
        arcpy.conversion.FeaturesToJSON(
            layer, str(out), "NOT_FORMATTED", "NO_Z_VALUES", "NO_M_VALUES",
            "GEOJSON", "WGS84", "USE_FIELD_NAME"
        )
        mb = out.stat().st_size / (1024 ** 2)
        print(f"{out} ({mb:.2f} MB)")
        if mb > 25:
            print("Viewer limit exceeded: create a smaller display subset.")
    print("Local exports only; review source licences before publishing.")

if __name__ == "__main__":
    main()
