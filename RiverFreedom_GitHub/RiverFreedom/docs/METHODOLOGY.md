# Scientific methodology and rationale

## Scope
The global map provides context and four basin maps compare the 2019 published connectivity assessment. The Danube graph analysis is a separate structural experiment using a 2024 barrier inventory. Basin selection was purposive, not a statistically representative sample.

## Spatial processing
Select HydroBASINS level 03 polygons using `HYBAS_ID`, drainage area and visual geographic verification. Extract selected polygons. Clip FFR reaches and barrier points to each basin. Use `INC = 1` for assessment statistics; no discharge filter for the analytical layers. Use separate display layers to avoid overplotting (regional display query `INC = 1 AND DIS_AV_CMS >= 10`; global intended threshold 100 m³/s, verify final project settings). Global barrier display uses recorded height ≥15 m; basin counts include all inventory records. Counts are not a census of every barrier.

Calculate geodesic clipped length `CLIP_KM` in kilometres, rather than summing original lengths that may extend beyond a polygon. Group by `CSI_FF2` (1 free-flowing, 2 stretches with good connectivity, 3 impacted). Divide class lengths by total classified length. Calculate `CSI_WEIGHT = CSI * CLIP_KM` and divide its sum by valid-score length. A length-weighted mean avoids assigning equal weight to short and long reaches. CSI integrates several human pressures, not dams alone. Barrier density = count / basin area × 10,000; optionally divide by assessed river length × 1,000 for an indicative network-normalised ratio.

## Directed graph
Select HydroRIVERS intersecting the Danube and group by `MAIN_RIV`, summing length and taking maximum upstream area. Dominant network ID 20498112 had 42,994 reaches, 197,883.76 km and maximum upstream area 786,749.3 km². Extract all reaches with that ID from the global dataset rather than clipping geometry, preserving links. Represent each reach as a weighted node, with an edge from `HYRIV_ID` to `NEXT_DOWN` when nonzero. Validate unique IDs, positive lengths, no missing links, one outlet, weak connectivity and acyclicity. The underlying graph is a tree.

## Barrier eligibility and fragmentation
Match GDW reach IDs directly. Exclude off-stream/unknown, unmatched, planned and removed/changed-status records, and outlet reach barriers for this implementation. Blank timeline is not proof of operation. 603 matched instream records before status filtering; 601 eligible after excluding two planned. Group by reach (542 groups, 42 multiple). Include locks and low-permeability dams in a deliberately simplified complete-obstruction scenario. Split each affected reach into two equal-length graph nodes, keep upstream connections on the first half, redirect its downstream connection from the second half and omit the edge between halves. No spatial geometry splitting is performed. Weakly connected components represent bidirectional structural connectivity under the scenario. Confirm length conservation and component count = number of cuts + 1.

## Connectivity metric
For zero passability and length as uniform habitat weight, simplified potamodromous DCI = 100 × sum((component length / total length)^2). This is the probability (scaled to 100) that two independently sampled points weighted by river length belong to the same component. Barrier-free reference = 100. Fragmented DCI = 8.5932. Largest component = 47,368.71 km (23.94%).

## Restoration experiment
For each blocked reach, independently restore the missing connection against the same fragmented baseline. In a tree this merges two distinct components of lengths A and B. DCI gain = 200 × A × B / total length². Merged length = A+B, not newly restored habitat. Rank descending by gain, break ties by reach ID. For multi-barrier reaches, restoration means joint passage restoration at all represented barriers. Validate the highest-ranked gain by explicitly adding the edge and recalculating DCI. Do not sum individual scenario gains to infer cumulative restoration; interactions require recalculation.

## Visualisation
Join scenario results to HydroRIVERS via HYRIV_ID. Export matching reaches. Extract actual barrier points for top ten scenarios (11 records), label by rank. Render the 2019 basin status maps separately from the restoration model. See walkthrough for design settings.
