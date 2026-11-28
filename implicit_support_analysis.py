"""Implicit support in credit ratings of Brazilian subsidiaries: pilot dataset.

Each row is one rating action in which the agency reports the issuer's
stand-alone credit profile and no explicit parent guarantee. "uplift_notches"
is the number of notches the agency added for expected group support.

Source: rating reports by S&P, Fitch and Moody's (2017-2026); the URL of each
report is in the source_url column. Illustrative sample:
bank criteria differ from corporate criteria, and national-scale notches are
not comparable to global-scale notches.
"""

import pandas as pd
import matplotlib.pyplot as plt

ROWS = [
    # issuer, parent group, agency, date, scale, sector,
    # stand-alone profile, final rating, uplift_notches, note, source_url
    ("Banco Volkswagen", "Volkswagen Group", "S&P", "2026-04-28", "national", "bank",
     "bra", "brAAA", 5, "",
     "https://www.vwfs.com.br/content/dam/bluelabel/valid/www-vwfs-com-br/rating/"
     "VOLKSWAGEN-FINANCIAL-SERVICES-2026-RELATORIO-DE-CREDITO-AAA-SP.pdf"),
    ("Banco BOCOM BBM", "Bank of Communications", "Fitch", "2023-08-16", "global", "bank",
     "bb- (VR)", "BBB- (LC IDR)", 3, "",
     "https://www.fitchratings.com/research/pt/banks/"
     "fitch-affirms-bocom-bbm-local-currency-idr-at-bbb-national-rating-at-aaa-bra-16-08-2023"),
    ("Banco BOCOM BBM", "Bank of Communications", "Fitch", "2024-06-18", "global", "bank",
     "bb (VR)", "BBB- (LC IDR)", 2, "",
     "https://www.fitchratings.com/research/banks/"
     "fitch-affirms-bocom-bbm-local-currency-idr-at-bbb-upgrades-viability-rating-to-bb-18-06-2024"),
    ("CPFL Energia", "State Grid", "Moody's", "2025-07-25", "global", "corporate",
     "Ba1 (capped by sovereign)", "Baa2", 2, "",
     "https://app.researchpool.com/provider/moodys-investors-service/"
     "moodys-ratings-assigns-baa2-to-cpfl-energia-outlook-stable-FLirrGYHQw"),
    ("Ampla", "Enel Americas", "S&P", "2017-03-06", "global", "corporate",
     "bb-", "BB", 1, "",
     "https://www.enel.com.br/content/dam/enel-br/investidores/rating/2017_MARCO.pdf"),
    ("Engie Brasil", "Engie", "Fitch", "2026-08-10", "global", "corporate",
     "bbb-", "BBB (LC IDR)", 1, "after parent's in-kind capital contribution (Jirau stake)",
     "https://www.fitchratings.com/research/pt/corporate-finance/"
     "fitch-upgrades-engie-brasil-lc-idr-to-bbb-affirms-fc-idr-at-bb-outlook-stable-10-08-2026"),
    ("Engie Brasil", "Engie", "Fitch", "2026-03-10", "global", "corporate",
     "bbb- (implied)", "BBB- (LC IDR)", 0, "rated on stand-alone profile; weak parent linkage",
     "https://www.fitchratings.com/research/pt/corporate-finance/"
     "fitch-assigns-aaa-bra-to-engie-brasils-proposed-16th-debentures-issuance-10-03-2026"),
    ("Raízen", "Shell / Cosan", "Fitch", "2026-02-09", "global", "corporate",
     "b", "B", 0, "no adjustment to stand-alone profile",
     "https://investidor10.com.br/acoes/link_comunicado/RAIZ3/31550"),
]

COLUMNS = ["issuer", "parent_group", "agency", "date", "scale", "sector",
           "standalone_profile", "final_rating", "uplift_notches", "note", "source_url"]


def build_dataset() -> pd.DataFrame:
    df = pd.DataFrame(ROWS, columns=COLUMNS)
    df["date"] = pd.to_datetime(df["date"])
    return df.sort_values("date").reset_index(drop=True)


def summarise(df: pd.DataFrame) -> None:
    u = df["uplift_notches"]
    print(f"Rating actions: {len(df)}")
    print(f"Distinct issuers: {df['issuer'].nunique()}")
    print(f"Uplift range: {u.min()} to {u.max()} notches")
    print(f"Mean uplift: {u.mean():.2f}  Median uplift: {u.median():.1f}")
    print(f"Actions with no uplift: {(u == 0).sum()}")
    print("\nMean uplift by sector:")
    print(df.groupby("sector")["uplift_notches"].agg(["count", "mean"]).round(2))
    print("\nMean uplift by agency:")
    print(df.groupby("agency")["uplift_notches"].agg(["count", "mean"]).round(2))


def plot(df: pd.DataFrame, path: str = "implicit_support_uplift.png") -> None:
    d = df.sort_values("uplift_notches")
    labels = [f"{r.issuer} ({r.agency}, {r.date:%b %Y})" for r in d.itertuples()]
    colors = ["#e0115f" if s == "bank" else "#0b1f4b" for s in d["sector"]]
    fig, ax = plt.subplots(figsize=(9, 4.8))
    ax.barh(labels, d["uplift_notches"], color=colors)
    for y, v in enumerate(d["uplift_notches"]):
        ax.text(v + 0.08, y, str(v), va="center", fontsize=9)
    ax.set_xlabel("Rating uplift attributed to group support (notches)")
    ax.set_xlim(0, 5.8)
    ax.set_title("Implicit support uplift in eight rating actions, Brazil 2017-2026")
    ax.spines[["top", "right"]].set_visible(False)
    fig.text(0.01, 0.01, "Magenta = banks (separate criteria). Banco Volkswagen is national scale.",
             fontsize=8)
    fig.tight_layout(rect=(0, 0.03, 1, 1))
    fig.savefig(path, dpi=200)


if __name__ == "__main__":
    data = build_dataset()
    data.to_csv("implicit_support_dataset.csv", index=False, date_format="%Y-%m-%d")
    summarise(data)
    plot(data)
