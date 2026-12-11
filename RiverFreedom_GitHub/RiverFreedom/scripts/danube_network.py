"""Directed reach graph, midpoint cuts, zero-passability DCI and ranking."""
import argparse,csv,math,json
from collections import defaultdict,Counter
from pathlib import Path
import networkx as nx

def build(rows):
    G=nx.DiGraph(); links={}
    for r,d,l in rows:
        if r in G or l is None or not math.isfinite(l) or l<=0: raise ValueError('Duplicate ID or invalid length')
        G.add_node(r,length_km=l); links[r]=d
    for r,d in links.items():
        if d!=0:
            if d not in G: raise ValueError(f'Missing downstream: {r}, {d}')
            G.add_edge(r,d)
    if not G or not nx.is_tree(G.to_undirected()) or not nx.is_directed_acyclic_graph(G) or sum(d==0 for d in links.values())!=1: raise ValueError('Expected a single directed drainage tree')
    return G,links

def eligibility(rows,G,links):
    eligible=defaultdict(list); excluded=Counter()
    for bid,r,status,timeline,rem in rows:
        status=str(status).strip().lower(); timeline=str(timeline or '').strip().lower()
        if status!='instream': excluded['Offstream or unknown']+=1
        elif r not in G: excluded['Unmatched']+=1
        elif timeline=='planned': excluded['Planned']+=1
        elif timeline in ('removed','destroyed','subsumed','under construction') or (rem is not None and rem>0): excluded['Removed or changed status']+=1
        elif links[r]==0: excluded['Outlet reach']+=1
        else: eligible[r].append(bid)
    return eligible,excluded

def fragment(G,links,eligible):
    F=G.copy(); cuts={}
    for r in eligible:
        d=links[r]; half=(r,'downstream_half'); l=G.nodes[r]['length_km']/2
        F.nodes[r]['length_km']=l; F.add_node(half,length_km=l)
        F.remove_edge(r,d); F.add_edge(half,d); cuts[r]=(r,half)
    return F,cuts

def components(G):
    groups=list(nx.weakly_connected_components(G)); lengths=[]; membership={}
    for i,c in enumerate(groups):
        lengths.append(math.fsum(G.nodes[n]['length_km'] for n in c))
        for n in c: membership[n]=i
    return lengths,membership

def dci(lengths):
    total=math.fsum(lengths); return 100*math.fsum((x/total)**2 for x in lengths)

def rank(G,F,cuts,eligible):
    lengths,membership=components(F); total=math.fsum(lengths); baseline=dci(lengths)
    assert math.isclose(total,math.fsum(d['length_km'] for _,d in G.nodes(data=True)),rel_tol=1e-9)
    assert len(lengths)==len(cuts)+1
    results=[]
    for r,(u,v) in cuts.items():
        assert membership[u]!=membership[v]
        a,b=lengths[membership[u]],lengths[membership[v]]; gain=200*a*b/total**2
        results.append(dict(HYRIV_ID=r,BARRIER_COUNT=len(eligible[r]),GDW_IDS=';'.join(map(str,sorted(eligible[r]))),COMP_A_KM=a,COMP_B_KM=b,MERGED_KM=a+b,BASE_DCI=baseline,DCI_GAIN=gain,RESTORED_DCI=baseline+gain))
    results.sort(key=lambda x:(-x['DCI_GAIN'],x['HYRIV_ID']))
    for i,x in enumerate(results,1): x['RANK']=i
    if results:
        check=F.copy(); check.add_edge(*cuts[results[0]['HYRIV_ID']]); assert math.isclose(dci(components(check)[0]),results[0]['RESTORED_DCI'],rel_tol=1e-9)
    return results,lengths

def main():
    import arcpy
    p=argparse.ArgumentParser(); p.add_argument('--rivers',required=True);p.add_argument('--barriers',required=True);p.add_argument('--out',required=True); a=p.parse_args()
    with arcpy.da.SearchCursor(a.rivers,['HYRIV_ID','NEXT_DOWN','LENGTH_KM'],where_clause='MAIN_RIV = 20498112') as rows: G,links=build(rows)
    with arcpy.da.SearchCursor(a.barriers,['GDW_ID','HYRIV_ID','INSTREAM','TIMELINE','REM_YEAR']) as rows: eligible,excluded=eligibility(rows,G,links)
    F,cuts=fragment(G,links,eligible); ranking,lengths=rank(G,F,cuts,eligible)
    out=Path(a.out);out.mkdir(parents=True,exist_ok=True)
    fields='RANK HYRIV_ID BARRIER_COUNT GDW_IDS COMP_A_KM COMP_B_KM MERGED_KM BASE_DCI DCI_GAIN RESTORED_DCI'.split()
    with (out/'Danube_Restoration_Ranking.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=fields);w.writeheader();w.writerows(ranking)
    summary=dict(reaches=len(G),edges=G.number_of_edges(),total_km=math.fsum(lengths),eligible=sum(map(len,eligible.values())),blocked_reaches=len(cuts),excluded=dict(excluded),components=len(lengths),largest_km=max(lengths),baseline_dci=dci(lengths),top=ranking[:10])
    (out/'Danube_model.json').write_text(json.dumps(summary,indent=2));print(json.dumps(summary,indent=2))
if __name__=='__main__': main()
