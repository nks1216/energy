import pandas as pd

c = pd.read_csv("data/interim/city/dallas_merge.csv")
c["DATE"] = pd.to_datetime(c["DATE"])
c["utc_timestamp"] = pd.to_datetime(c["utc_timestamp"], utc=True)

m = c[c["REPORT_TYPE"].isin(["FM-15", "FM-16"])].copy()
z = m["REM"].astype("string").str.extract(r"\b(\d{2})(\d{2})(\d{2})Z\b")   # DDHHMMZ
m["z_day"], m["z_hour"], m["z_min"] = z[0].astype(float), z[1].astype(float), z[2].astype(float)
m = m.dropna(subset=["z_day"])

u = m["utc_timestamp"]
ok = (u.dt.day == m["z_day"]) & (u.dt.hour == m["z_hour"]) & (u.dt.minute == m["z_min"])
print("rows checked:", len(m), "  mismatches:", int((~ok).sum()))
print(m.loc[~ok, ["DATE", "REPORT_TYPE", "utc_timestamp", "REM"]].head(10).to_string())

off = (u.dt.tz_localize(None) - m["DATE"]).dt.total_seconds() / 3600
print(off.groupby(m["DATE"].dt.month).agg(["min", "max"]))