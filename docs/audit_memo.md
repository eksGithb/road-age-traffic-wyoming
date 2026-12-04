# Metadata audit: can the USGS traffic values be our main outcome?

**Owner:** Rawane (Sprint 1, "Metadata audit + data dictionary")
**Sources:** USGS data release metadata, Inman et al. (2024), DOI [10.5066/P137JNBY](https://doi.org/10.5066/P137JNBY)
(`data/raw/Inman_etal_2024_RoadTrafficMetaData.xml`). Section names below are from that file.
Paper: Inman et al. (2024), *Ecological Indicators* 166, 112410. Its Appendix B lists all 64 traffic covariates.

## Answer

**USGS traffic (log(1 + AADT), 2020) stays the main outcome.** Road age is not listed as a traffic-model input.
But age and traffic share road class and network position, and traffic is only predicted for years after a road's
build year. So every model controls for road class and distance to the interstate, and measured counts are a
robustness check (Nandita, slide 13).

## Covariate table (traffic model)

The traffic model is XGBoost, fit in two stages:
1. **Stage 1:** WYDOT counts on 6,707 km of ELRS routes, 64 covariates.
2. **Stage 2:** those predictions on 44,571 km, extended to every road.

Grouped by the data sources the metadata names ("Predicting Traffic Volume" step, sources used):

| Group | Covariates (source) | Related to road age or network position? |
|---|---|---|
| Roadway characteristics | Road class `ENTITY_LAB` (USGS Roads / Road Labels); WYDOT ELRS route attributes | **Yes.** Road class is also in our model, and older roads are mostly major roads |
| Network access | Nearest access to the National Freight Network (FAF5) | **Yes**, network position |
| Settlement | Incorporated places (TIGER) | Indirectly: older roads cluster near towns |
| Land use | Distance to and density of cultivated land (NLCD 2016) and crops (Cropscape), 100 km Gaussian kernel | No |
| Recreation | Distance to national parks (Federal Lands) and yearly park visits; trailheads, snowmobile and ATV parking; Forest Service recreation sites; conservation easements (NCE) | No |
| Other destinations | Distance to and density of municipal waste sites | No |
| Validation only | HPMS (2012–2018), Pinedale axle counters | Not inputs |

The metadata gives sources, not all 64 individual covariates. Check Appendix B of the paper before the final report.

## Three questions

**Q1. Was road age an input to the traffic model? No.**
None of the road-age sources (DLGs, HISDAC, energy wells, wind turbines, mines) appear among the traffic-model
sources. But age does decide *which* roads get a prediction. Per "Predicting Traffic Volume", traffic is predicted
"for the roads presumed to be present in a given year based on each road's estimated age."

**Q2. Were centrality or graph metrics shared? Partly.**
Road age uses the network directly. "Assigning Age to Roads", Step iv, assigns ages using "the age and centrality of
neighboring roads". The traffic model uses road class and network-access distances (FAF5), but the metadata names no
centrality metric for it. So both datasets lean on network position, and we treat Q2 as a likely shared input.

**Q3. How are years before a road was built handled? Missing, not zero.**
Every `a_YYYY_p` field codes those years as **-9999**: "the road does not exist for this year (based on road_age),
the model could not make a prediction, or prediction interval estimate is not reliable." We drop -9999 values. They
are never zeros.

## Error rates and units

| Quantity | Value | Source (metadata) |
|---|---|---|
| Traffic units | Average annual daily traffic (AADT), all vehicles (`a_`) and trucks (`t_`) | Attribute definitions |
| Traffic R² (all vehicles) | mean 0.84 (SD 0.05) | Attribute accuracy |
| Traffic MAE vs. WYDOT | all vehicles 377.6 (SD 56.2) on average; trucks 52.3 | Attribute accuracy |
| Traffic MAE by year (paper) | about 269–517 AADT | Paper |
| Traffic vs. HPMS 2012–2018 | R² 0.435, slope 0.438 (p < 0.001) | Attribute accuracy |
| Road-age accuracy | 87.8% correct on whether a road existed in 1994 (1,381 roads); 63% correct build-year interval for roads built after 1994 | Attribute accuracy |
| Road-age range | 1986–2015; **1986 means "existed by 1986"**, not built in 1986 | `road_age` definition |

## What this means for Sprint 2

| Decision | Why |
|---|---|
| **Main outcome:** USGS 2020 traffic, log(1 + AADT) | Q1 = No |
| **Required controls:** road class and log distance to the interstate | Shared inputs (Q2) |
| **Pre-1986 flag** (`pre1986`) | `road_age` is left-censored at 1986 |
| **Drop -9999** | Q3: not observed, not zero |
| **Nandita's robustness task:** refit on measured traffic (HPMS 2020 segments, `hpms_wy_2020.gpkg`) | Tests the USGS outcome against measured counts |
| **Caveat for the report:** traffic is a model output, so its error passes into ours | MAE is about 270–520 vehicles/day |
