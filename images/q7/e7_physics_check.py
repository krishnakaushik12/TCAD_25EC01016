import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

model_files = {
    "Baseline (All models)": "bothpresent.csv",
    "Without Enormal": "NO-Enor.csv",
    "Without HighFieldSaturation": "No-Highsat.csv",
}

device_width_um = 1.0

physics_curves = {}
summary_rows = []

for model_name, file_name in model_files.items():
    table = pd.read_csv(file_name)
    table = table.iloc[:, :2]
    table.columns = ["gate_voltage", "drain_current"]

    gate_voltage = table["gate_voltage"].to_numpy(dtype=float)
    drain_current = np.abs(table["drain_current"].to_numpy(dtype=float))

    order = np.argsort(gate_voltage)
    gate_voltage = gate_voltage[order]
    drain_current = drain_current[order]

    gate_voltage, unique_indices = np.unique(gate_voltage, return_index=True)
    drain_current = drain_current[unique_indices]

    id_max = np.interp(gate_voltage.max(), gate_voltage, drain_current)

    physics_curves[model_name] = {
        "gate_voltage": gate_voltage,
        "drain_current": drain_current,
    }

    summary_rows.append(
        {
            "Model": model_name,
            "VGS_max (V)": gate_voltage.max(),
            "ID at VGS_max (µA/µm)": id_max * 1e6 / device_width_um,
        }
    )

figure_physics, (axis_linear, axis_log) = plt.subplots(1, 2, figsize=(13, 5))

for model_name, curve in physics_curves.items():
    axis_linear.plot(
        curve["gate_voltage"],
        curve["drain_current"] * 1e6 / device_width_um,
        linewidth=1.8,
        label=model_name,
    )
    positive_mask = curve["drain_current"] > 0
    axis_log.semilogy(
        curve["gate_voltage"][positive_mask],
        curve["drain_current"][positive_mask] / device_width_um,
        linewidth=1.8,
        label=model_name,
    )

axis_linear.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
axis_linear.set_ylabel("Drain current $I_D$ (µA/µm)")
axis_linear.set_title("(a) Physics model comparison — Linear scale")
axis_linear.set_ylim(bottom=0)
axis_linear.grid(True, alpha=0.3)
axis_linear.legend()

axis_log.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
axis_log.set_ylabel("Drain current $I_D$ (A/µm)")
axis_log.set_title("(b) Physics model comparison — Logarithmic scale")
axis_log.grid(True, which="both", alpha=0.3)
axis_log.legend()

figure_physics.tight_layout()
figure_physics.savefig("E7_physics_check.png", dpi=300)

summary_table = pd.DataFrame(summary_rows)
summary_table.to_csv("E7_summary.csv", index=False)
print(summary_table.round(3).to_string(index=False))

plt.show()
