"""Reproduce the assessed-river summaries using local ArcGIS data."""
import argparse, csv, math
from pathlib import Path
from collections import defaultdict

def main():
    import arcpy
    p=argparse.ArgumentParser()
    for k in ('ffr','basin','barriers','gdb','name','out'): p.add_argument('--'+k,required=True)
    a=p.parse_args(); out=Path(a.out); out.mkdir(parents=True,exist_ok=True)
    rivers=str(Path(a.gdb)/(a.name+'_Rivers_Analysis'))
    barriers=str(Path(a.gdb)/(a.name+'_Barriers_All'))
    for f in (rivers,barriers):
        if arcpy.Exists(f): raise FileExistsError(f)
    lyr=arcpy.management.MakeFeatureLayer(a.ffr,'ffr_assessed','INC = 1')[0]
    arcpy.analysis.PairwiseClip(lyr,a.basin,rivers)
    arcpy.analysis.PairwiseClip(a.barriers,a.basin,barriers)
    arcpy.management.CalculateGeometryAttributes(rivers,[['CLIP_KM','LENGTH_GEODESIC']],length_unit='KILOMETERS')
    arcpy.management.AddField(rivers,'CSI_WEIGHT','DOUBLE')
    arcpy.management.CalculateField(rivers,'CSI_WEIGHT','!CSI! * !CLIP_KM! if !CSI! is not None else None','PYTHON3')
    groups=defaultdict(lambda:[0,0.0]); valid_length=weighted=0.0; missing=0
    with arcpy.da.SearchCursor(rivers,['CSI_FF2','CLIP_KM','CSI']) as rows:
        for c,l,s in rows:
            if l is None or not math.isfinite(l) or l<0: raise ValueError('Invalid length')
            groups[c][0]+=1; groups[c][1]+=l
            if s is not None and math.isfinite(s) and 0<=s<=100: valid_length+=l; weighted+=s*l
            else: missing+=1
    total=sum(v[1] for v in groups.values())
    if not total or not valid_length: raise ValueError('Empty assessed network')
    with (out/(a.name+'_connectivity.csv')).open('w',newline='') as f:
        w=csv.writer(f); w.writerow(['CSI_FF2','FREQUENCY','SUM_CLIP_KM','PERCENT_ALL_ASSESSED']);
        for c,(n,l) in sorted(groups.items(),key=lambda t:str(t[0])): w.writerow([c,n,l,100*l/total])
    print({'total_km':total,'weighted_CSI':weighted/valid_length,'valid_score_km':valid_length,'invalid_score_count':missing,'barriers':int(arcpy.management.GetCount(barriers)[0])})
if __name__=='__main__': main()
