# Implicit Support in Credit Ratings of Brazilian Subsidiaries: Pilot Dataset

Renan Pimentel

**Preliminary results, work in progress. Please do not cite or circulate.**

A pilot dataset of eight credit-rating actions on six Brazilian subsidiaries (2017–2026) in which S&P, Fitch or Moody's reports the issuer's stand-alone credit profile, states that there is no explicit parent guarantee, and adds rating notches for expected support from the parent group ("implicit support").

## Files

| File | Content |
|---|---|
| `index.html` | Self-contained page with the chart, table, method, limits, code and data. Opens in any browser, offline included. |
| `implicit_support_dataset.csv` | The dataset, one row per rating action, with a link to each rating report. |
| `implicit_support_analysis.py` | Python script that rebuilds the dataset, prints summary statistics and draws the chart. |
| `implicit_support_uplift.png` | The chart produced by the script. |

## Variables

- `issuer`: rated Brazilian entity
- `parent_group`: controlling group
- `agency`: rating agency
- `date`: date of the rating action (YYYY-MM-DD)
- `scale`: rating scale (national or global)
- `standalone_profile`: stand-alone credit profile reported by the agency (VR for Fitch banks)
- `final_rating`: rating after group support
- `sector`: `bank` or `corporate` (non-financial)
- `uplift_notches`: notches added by the agency for group support
- `note`: context for the rating action
- `source_url`: link to the rating report, or to the copy the issuer published

## Reproducing the results

```
pip install pandas matplotlib
python implicit_support_analysis.py
```

## Limits

The sample is small and illustrative, not representative. Banks are rated under separate criteria. National-scale notches (Banco Volkswagen) are not comparable to global-scale notches.

## License

Data and text: CC BY 4.0. Code: MIT.
