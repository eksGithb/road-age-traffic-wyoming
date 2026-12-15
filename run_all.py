"""Run every notebook in the README's run order and save each one WITH its outputs.

Usage, from the repository root:
    python run_all.py              # everything (downloads the raw data first: needs internet, ~30-60 min)
    python run_all.py --from 4     # start at step 4 (skip the data download and rebuild)
    python run_all.py --only 10    # run one step

Each notebook is executed in place (the .ipynb is overwritten with its outputs). If one fails, the script stops and
prints which one, so you can open it and look at the error.
"""
import sys, time
import nbformat
from nbclient import NotebookClient   # installed with Jupyter

STEPS = [
    "acquire_data",               # 1  raw downloads into data/raw/ (Nandita)
    "sprint1_clean_network",      # 2  roads_clean.parquet, adjacency.npz (Trent)
    "sprint1_variables",          # 3  snapshot_2020.parquet (Nandita)
    "sprint1_data_dictionary",    # 4  (Rawane)
    "sprint1_eda_plots",          # 5  (Hyowon)
    "kevin_sprint1_2",            # 6  correlogram, county blocks, Conley SEs (Kevin)
    "sprint2_baseline_ols",       # 7  (Rawane)
    "sprint2_spatial_error",      # 8  (Hyowon)
    "sprint2_moran",              # 9  (Trent; needs 8)
    "sprint4_wild_bootstrap",     # 10 (Kevin)
    "sprint2_beta_age_table",     # 11 (Hyowon; needs 7, 6, 10, 8)
    "sprint2_robustness",         # 12 (Nandita; needs data/raw/hpms_wy_2020.gpkg)
    "tier2_ml",                   # 13 M0 + M1 (Kevin)
    "sprint2_memo",               # 14 (Rawane)
    "sprint3_spatial_lags",       # 15 (Trent)
    "sprint3_permutation",        # 16 (Nandita)
    "sprint3_extrapolation",      # 17 (Hyowon)
    "sprint3_results_draft",      # 18 (Rawane)
    "sprint4_tuning",             # 19 nested county-blocked tuning of RF/XGBoost, M0 (Kevin; needs 13)
]

args = sys.argv[1:]
start = int(args[args.index("--from") + 1]) if "--from" in args else 1
only = int(args[args.index("--only") + 1]) if "--only" in args else None

for k, name in enumerate(STEPS, start=1):
    if (only and k != only) or (not only and k < start):
        continue
    t0 = time.time()
    print(f"[{k:>2}/{len(STEPS)}] {name}.ipynb ...", flush=True)
    path = f"notebooks/{name}.ipynb"
    nb = nbformat.read(path, as_version=4)
    try:
        NotebookClient(nb, timeout=None, kernel_name="python3",
                       resources={"metadata": {"path": "notebooks"}}).execute()
    except Exception as e:
        nbformat.write(nb, path)          # keep the outputs up to the error, so you can see it in Jupyter
        print(e)
        sys.exit(f"\nStopped at step {k}: notebooks/{name}.ipynb failed. Open it in Jupyter to see the error, fix it, "
                 f"then continue with:  python run_all.py --from {k}")
    nbformat.write(nb, path)
    print(f"      done in {time.time() - t0:,.0f} s", flush=True)
print("\nAll notebooks ran and were saved with their outputs.")
