# Limitations and quality assurance

- CSI (2019) and GDW inventory (2024) represent different dates and coverage. They cannot establish current connectivity or a causal change over time.
- CSI uses assessed reaches only; structural DCI uses the complete extracted HydroRIVERS tree. Do not compare scores directly.
- GDW completeness varies geographically; a low count is not proof of low pressure. Missing barrier heights are not evidence of small dams.
- Direct reach-ID matching is not independent verification of actual barrier placement or passability. One unmatched instream record was excluded. Verify country/name/location records before site-specific interpretation; names may be absent or cross-border.
- All eligible barriers are assumed impassable, including locks and low-permeability dams. Unknown operational status is not confirmed active status. No species, direction-specific passage, seasonality, habitat quality, costs, energy, safety or social impacts were evaluated.
- Reach midpoint positions and grouped barriers simplify within-reach fragmentation. The model does not represent separate fragments between multiple barriers in a reach, delta distributaries or alternate paths absent from HydroRIVERS.
- Ranking is a structural sensitivity experiment, not a removal recommendation. Combined length is not new habitat. A relative 11.4% improvement is not 11.4 percentage points; gain is 0.9797 DCI points.
- Reported topology: 42,994 nodes, 42,993 links, no duplicates or missing links, one outlet (20498112), one component, acyclic. Model conserved length; 542 cuts yielded 543 components; top scenario explicitly validated in the interactive session.
- Reconstructed scripts require local ArcGIS inputs; they have not been run against the original datasets here. Verify all output totals and valid CSI denominators against recorded results. Final poster screenshot is supplied by the author; layout and print resolution should be checked locally.
- Verify the basin IDs, especially Nile and Amazon, against the saved feature classes before independent reproduction. The reported areas are from the original workflow, not independent measurements here.
