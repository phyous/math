# /// script
# requires-python = ">=3.12"
# dependencies = ["fair==2.3.0","numpy==2.6.0","pandas==3.1.2","scipy==1.18.1","xarray==2026.12.0"]
# ///
"""Fresh FaIR calculations on unmodified local RCMIP v5.1.0 files.

uv run --python 3.12 simulate.py DIRECTORY OUTPUT [--all] [--balanced] [--probes]
No downloading. DIRECTORY contains the two CSV files identified below.
Use an empty OUTPUT. Default runs only 17 trajectories for each scenario.
With --all, also run every coalition from scratch including controls.
With --probes, also save fresh responses at the complements of the training masks.
"""

import argparse
import hashlib
import tempfile
from pathlib import Path

import numpy as np
import pandas as pd
from fair import FAIR
from fair.fair import DEFAULT_SPECIES_CONFIG_FILE

from check import design, report, save17

HASH = {
    "radiative-forcing": "15ef911f0ea9854847dcd819df300cedac5fd001c6e740f2c5fdb32761ddec8b",
    "concentrations": "b6749ea32cc36eb0badc5d028b5b7b7bbcc56606144155fa2c0c3f9ceeac18c9",
}
GASES = ["CO2", "CH4", "N2O"]
ERF = {
    "Aerosol-radiation interactions": "Aerosols|Aerosols-radiation Interactions",
    "Aerosol-cloud interactions": "Aerosols|Aerosols-cloud Interactions",
    "Tropospheric ozone": "Tropospheric Ozone",
    "Stratospheric ozone": "Stratospheric Ozone",
    "Land use": "Albedo Change",
    "Light absorbing particles on snow and ice": "Other|BC on Snow",
    "Stratospheric water vapour": "Other|CH4 Oxidation Stratospheric H2O",
    "Contrails": "Other|Contrails and Contrail-induced Cirrus",
    "Other WMGHGs": "Other|Other WMGHGs",
    "Solar": "Solar",
    "Volcanic": "Volcanic",
}
LABEL = GASES + list(ERF)
KIND = [
    "co2",
    "ch4",
    "n2o",
    "ari",
    "aci",
    "unspecified",
    "unspecified",
    "land use",
    "lapsi",
    "h2o stratospheric",
    "contrails",
    "unspecified",
    "solar",
    "volcanic",
]


def drivers(folder, scenario):
    data = {}
    for tag, expected in HASH.items():
        f = folder / f"rcmip-{tag}-annual-means-v5-1-0.csv"
        if hashlib.sha256(f.read_bytes()).hexdigest() != expected:
            raise ValueError(f"unexpected source file {f.name}")
        df = pd.read_csv(f)
        select = df[(df.Scenario == scenario) & (df.Region == "World")]
        for k in range(14):
            if (tag == "concentrations") != (k < 3):
                continue
            name = LABEL[k]
            if k < 3:
                key = "Atmospheric Concentrations|" + name
            else:
                branch = "Natural" if k >= 12 else "Anthropogenic"
                key = f"Effective Radiative Forcing|{branch}|{ERF[name]}"
            rows = select[select.Variable == key]
            assert len(rows) == 1, (key, len(rows))
            numbers = rows[[str(y) for y in range(1750, 2101)]].to_numpy(dtype=float)[0]
            ok = np.flatnonzero(np.isfinite(numbers))
            data[k] = np.interp(np.arange(351), ok, numbers[ok])
    table = np.array([data[k] for k in range(14)])
    return table


def integrate(config, forcings, masks):
    model = FAIR(ghg_method="meinshausen2020")
    model.define_time(1750, 2100, 1)
    model.define_scenarios([str(i) for i in masks])
    model.define_configs(["fixed"])
    species = {
        name: {
            "type": KIND[k],
            "input_mode": "concentration" if k < 3 else "forcing",
            "greenhouse_gas": k < 3,
            "aerosol_chemistry_from_emissions": False,
            "aerosol_chemistry_from_concentration": False,
        }
        for k, name in enumerate(LABEL)
    }
    model.define_species(LABEL, species)
    model.allocate()
    model.fill_species_configs(config)
    start = forcings[:, 0]
    anomaly = forcings - start[:, None]
    for k in range(14):
        switch = (np.array(masks) >> k) & 1
        block = anomaly[k, :, None] * switch[None, :]
        if k < 3:
            model.concentration.data[:, :, 0, k] = np.where(
                switch[None, :], forcings[k, :, None], start[k]
            )
        else:
            model.forcing.data[:, :, 0, k] = block
    for key, value in zip(
        (
            "ocean_heat_capacity",
            "ocean_heat_transfer",
            "deep_ocean_efficacy",
            "forcing_4co2",
        ),
        ([4.0, 12.0, 80.0], [1.1, 0.7, 0.3], 1.1, 7.4),
        strict=True,
    ):
        model.climate_configs[key].data[0] = value
    assert not model.climate_configs["stochastic_run"].data.any()
    model.stochastic_forcing.data.fill(0.0)
    model.temperature.data[0] = 0.0
    model.run(progress=False)
    assert not any(
        model._routine_flags.get(f, False)
        for f in (
            "ari",
            "aci",
            "land use",
            "lapsi",
            "h2o stratospheric",
            "ozone",
            "contrails",
        )
    )
    result = model.temperature.data[:, :, 0, 0].T.copy()
    assert np.isfinite(result).all()
    return result


def main():
    p = argparse.ArgumentParser()
    p.add_argument("folder", type=Path)
    p.add_argument("output", type=Path)
    p.add_argument("--all", action="store_true")
    p.add_argument("--balanced", action="store_true")
    p.add_argument("--probes", action="store_true")
    p.add_argument("--batch", type=int, default=384)
    args = p.parse_args()
    args.output.mkdir(exist_ok=False, parents=True)
    with tempfile.TemporaryDirectory() as tmp:
        cfg = Path(tmp) / "species.csv"
        base = pd.read_csv(DEFAULT_SPECIES_CONFIG_FILE, index_col=0)
        for k, alias in [
            (5, "Ozone"),
            (6, "Ozone"),
            (11, "Aerosol-radiation interactions"),
        ]:
            base.loc[LABEL[k]] = base.loc[alias]
        base.to_csv(cfg)
        for scenario in ["ssp585", "ssp245", "ssp126"]:
            print(scenario, flush=True)
            inputs = drivers(args.folder, scenario)
            train, balanced = design()
            obs = integrate(cfg, inputs, train)
            save17(args.output, scenario, obs)
            if args.probes:
                masks = (1 << 14) - 1 - train
                probes = integrate(cfg, inputs, masks)
                np.savetxt(
                    args.output / (scenario + "-probes.csv"),
                    np.column_stack([np.arange(1750, 2101), probes.T]),
                    fmt=["%d"] + ["%.17g"] * 17,
                    delimiter=",",
                    header="year," + ",".join(map(str, masks)),
                    comments="",
                )
            extra = integrate(cfg, inputs, balanced) if args.balanced else None
            control = None
            if args.all:
                control = np.empty((16384, 351))
                for i in range(0, len(control), args.batch):
                    j = min(i + args.batch, len(control))
                    control[i:j] = integrate(cfg, inputs, range(i, j))
                    if j // 4096 > i // 4096:
                        print(j, "control trajectories", flush=True)
            report(scenario, obs, extra, control, args.output)


if __name__ == "__main__":
    main()
