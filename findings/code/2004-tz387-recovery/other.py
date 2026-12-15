from catalog import *
import catalog as base

base.P = CubicSpline(
    np.arange(2430000.0, 2462001.0, 2.0), planets(np.arange(2430000.0, 2462001.0, 2.0))
)
allfields = fields.copy()
allts = np.array(ts)
hits = []
for stamp in np.unique(Q["ep"]):
    if stamp == b"K2669":
        continue
    k = stamp.decode()
    base.ep = ep = Time(
        f"{int(k[0], 36) * 100 + int(k[1:3]):04d}-{int(k[3], 36):02d}-{int(k[4], 36):02d}",
        scale="tt",
    ).tdb.jd
    ii = np.flatnonzero((Q["ep"] == stamp) & (Q["a"] > 0) & (Q["e"] < 1))
    if len(ii) == 0:
        continue
    separations = np.empty((len(ii), 3))
    for sg in [1, -1]:
        order = np.argsort(sg * allts)
        order = order[sg * (allts[order] - ep) > 0]
        if not len(order):
            continue
        base.ts = allts[order]
        base.fields = np.ascontiguousarray(allfields[order])
        separations[:, order] = seek(ii, 3.0)
    for n, x in zip(ii, separations):
        hits.append([Q["name"][n].decode().strip(), k, *x])
z = pd.DataFrame(hits, columns=["name", "epoch", "apr", "jun", "feb"])
z.to_csv("other.csv", index=False)
print(len(z), z.iloc[:, 2:].min())
