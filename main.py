"""Kitchen Perfumery: inspired-by Santal 33 formula (stdlib only)."""
import os

ENTRY = """Inspired-by Santal 33 (not affiliated). Stocks as written; 10%/1% in DPG; scale 0.01g.
TOP 1.10g (11%): bergamot FCF 0.42, cardamom EO 10% 0.48, pink pepper 0.20.
HEART 1.90g (19%): Hedione 0.80, methyl ionone gamma 0.50, cypriol EO 10% 0.35, violet leaf abs. 1% 0.25.
BASE 7.00g (70%): Sandalore 2.10, Polysantol 0.85, Javanol 0.55, Iso E Super 1.45, Habanolide 0.95, Cashmeran 0.40, Ambroxan 10% 0.35, cedarwood Virginia 0.20, isobutyl quinoline 1% 0.15.
Total 10.00g. Sandalwood leads creamy; cardamom/violet lift, cypriol/leather dry it smoky; none dominates.
Method: base, heart, then top in amber vial; stir, seal, macerate dark 14 days, swirl daily. Dilute 18% EDP: 1.80g concentrate + 8.20g perfumer's alcohol = 10.00g. Macerate 21 days <25C, chill 24h, filter, rest 48h.
Check: blotter day 7; skin only day 14+ post-dilution. Too dry: next batch +0.10g Habanolide, -0.10g Iso E Super.
Safety: obey SDS/IFRA; patch-test inner arm 24-48h; never wear concentrate; flammable."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR") or "."
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
