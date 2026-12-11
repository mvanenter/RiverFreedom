"""Create spatial ranking outputs without modifying source feature classes."""
import argparse,csv
from pathlib import Path

def main():
    import arcpy
    p=argparse.ArgumentParser()
    for k in ('rivers','barriers','ranking','gdb'):p.add_argument('--'+k,required=True)
    a=p.parse_args()
    with open(a.ranking,newline='') as f: rows=list(csv.DictReader(f))
    byreach={int(r['HYRIV_ID']):r for r in rows}; bybarrier={int(b):int(r['RANK']) for r in rows if int(r['RANK'])<=10 for b in r['GDW_IDS'].split(';')}
    line=str(Path(a.gdb)/'Danube_Restoration_Priority'); point=str(Path(a.gdb)/'Danube_Top10_Restoration')
    for dest in (line,point):
        if arcpy.Exists(dest):raise FileExistsError(dest)
    def extract(src,field,ids,dest):
        arcpy.analysis.Select(src,dest,field+' IN ('+','.join(map(str,ids))+')')
    extract(a.rivers,'HYRIV_ID',byreach,line); extract(a.barriers,'GDW_ID',bybarrier,point)
    for name,typ in [('REST_RANK','LONG'),('DCI_GAIN','DOUBLE'),('PRIORITY','TEXT')]:arcpy.management.AddField(line,name,typ)
    with arcpy.da.UpdateCursor(line,['HYRIV_ID','REST_RANK','DCI_GAIN','PRIORITY']) as cur:
        for r in cur:
            x=byreach[r[0]]; n=int(x['RANK']); r[1:]=[n,float(x['DCI_GAIN']),'1 - Highest ranked' if n==1 else '2 - Top 5' if n<=5 else '3 - Top 10' if n<=10 else '4 - Other scenarios'];cur.updateRow(r)
    arcpy.management.AddField(point,'REST_RANK','LONG')
    with arcpy.da.UpdateCursor(point,['GDW_ID','REST_RANK']) as cur:
        for r in cur:r[1]=bybarrier[r[0]];cur.updateRow(r)
    print('Reach and point counts:',arcpy.management.GetCount(line)[0],arcpy.management.GetCount(point)[0])
if __name__=='__main__':main()
