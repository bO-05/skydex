from fit import *


def check():
    results = []
    for model in ["full", "moons", "point"]:
        z = np.load(model + ".npz")
        Y = z["y"]
        A = z["A"]
        base = noise()
        p, e, _, _ = fit(Y, A, ["pre"], base)
        ds = np.linalg.norm(e.reshape(-1, 2), axis=1)[:51]
        for case, C in [
            ("baseline", base),
            ("robust", base.copy()),
            ("equal", noise(kind="equal")),
            ("tight", noise(0.12, 0.08)),
            ("loose", noise(0.35, 0.3)),
        ]:
            if case != "baseline":
                for i in np.where(ds > 2)[0]:
                    C[i * 2 : i * 2 + 2, i * 2 : i * 2 + 2] += np.eye(2) * 1e6
            for train in [
                ["pre"],
                ["pre", "feb"],
                ["pre", "jun"],
                ["pre", "feb", "jun"],
            ]:
                p, e, cov, sq = fit(Y, A, train, C)
                if model == "full" and case == "robust":
                    x = init + p * steps
                    err, B = resid(x, model)
                    dp, _, _, _ = fit(err, B, train, C)
                    x += dp * steps
                    e, B = resid(x, model)
                    _, _, cov, sq = fit(e, B, train, C)
                    print(train, round(sq, 1), report(e), flush=True)
                    np.savez("rob_" + "_".join(train), x=x, cov=cov)
                    obs.assign(east=e[::2], north=e[1::2]).to_csv(
                        "rob_" + "_".join(train) + ".csv", index=False
                    )
                rms = np.sqrt(np.mean(e[:102].reshape(-1, 2)[ds <= 2] ** 2))
                f, j = report(e)
                results.append(
                    [
                        model,
                        case,
                        "+".join(train),
                        sq,
                        rms,
                        *f,
                        np.linalg.norm(f),
                        *j,
                        np.linalg.norm(j),
                    ]
                )
    pd.DataFrame(
        results,
        columns="model errors fitted chi2 early_trimmed_rms feb_east feb_north feb_norm jun_east jun_north jun_norm".split(),
    ).to_csv("model-comparison.csv", index=False, float_format="%.5f")


if __name__ == "__main__":
    check()
