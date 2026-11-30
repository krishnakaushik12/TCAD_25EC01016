import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

gate_voltage_files = {
    0.3: "0.3.csv",
    0.6: "0.6.csv",
    0.9: "0.9.csv",
    1.5: "1.5.csv",
}

device_width_um = 1.0
saturation_vds = 1.0

output_curves = {}
for gate_voltage, file_name in gate_voltage_files.items():
    table = pd.read_csv(file_name)
    table = table.iloc[:, :2]
    table.columns = ["drain_voltage", "drain_current"]

    drain_voltage = table["drain_voltage"].to_numpy(dtype=float)
    drain_current = np.abs(table["drain_current"].to_numpy(dtype=float))

    order = np.argsort(drain_voltage)
    drain_voltage = drain_voltage[order]
    drain_current = drain_current[order]

    drain_voltage, unique_indices = np.unique(drain_voltage, return_index=True)
    drain_current = drain_current[unique_indices]

    output_conductance = np.gradient(drain_current, drain_voltage)

    output_curves[gate_voltage] = {
        "drain_voltage": drain_voltage,
        "drain_current": drain_current,
        "output_conductance": output_conductance,
    }

figure_output, (axis_current, axis_conductance) = plt.subplots(1, 2, figsize=(13, 5))

for gate_voltage, curve in output_curves.items():
    curve_label = f"$V_{{GS}}$ = {gate_voltage} V"
    axis_current.plot(
        curve["drain_voltage"],
        curve["drain_current"] * 1e6 / device_width_um,
        linewidth=1.8,
        label=curve_label,
    )
    axis_conductance.plot(
        curve["drain_voltage"],
        curve["output_conductance"] * 1e6 / device_width_um,
        linewidth=1.8,
        linestyle="--",
        label=curve_label,
    )

axis_current.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
axis_current.set_ylabel("Drain current $I_D$ (µA/µm)")
axis_current.set_title("(a) Output characteristics ($I_D$ vs $V_{DS}$)")
axis_current.grid(True, alpha=0.3)
axis_current.legend()

axis_conductance.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
axis_conductance.set_ylabel("Output conductance $g_d$ (µS/µm)")
axis_conductance.set_title("(b) Output conductance ($g_d$ = $\\partial I_D / \\partial V_{DS}$)")
axis_conductance.grid(True, alpha=0.3)
axis_conductance.legend()

figure_output.tight_layout()
figure_output.savefig("E6_output_characteristics.png", dpi=300)

highest_vgs = max(output_curves.keys())
highest_curve = output_curves[highest_vgs]
eval_vds = min(saturation_vds, highest_curve["drain_voltage"].max())

id_sat = np.interp(eval_vds, highest_curve["drain_voltage"], highest_curve["drain_current"])
gd_sat = np.interp(eval_vds, highest_curve["drain_voltage"], highest_curve["output_conductance"])
ro_kohm_um = (1.0 / gd_sat) * device_width_um / 1e3

summary_table = pd.DataFrame(
    [
        {
            "VGS (V)": highest_vgs,
            "VDS (V)": eval_vds,
            "ID (µA/µm)": id_sat * 1e6 / device_width_um,
            "gd (µS/µm)": gd_sat * 1e6 / device_width_um,
            "ro (kΩ·µm)": ro_kohm_um,
        }
    ]
)
summary_table.to_csv("E6_summary.csv", index=False)
print(summary_table.round(3).to_string(index=False))

plt.show()
