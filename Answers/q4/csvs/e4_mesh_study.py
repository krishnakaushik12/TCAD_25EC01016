import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

mesh_files = {
    "No interface refinement": "nr.csv",
    "Interface refinement = 1 nm": "1nm.csv",
    "Interface refinement = 0.3 nm": "0.3.csv",
}

device_width_um = 1.0
evaluation_vgs = 3.0

mesh_curves = {}
for mesh_name, file_name in mesh_files.items():
    table = pd.read_csv(file_name)
    table = table.iloc[:, :2]
    table.columns = ["gate_voltage", "drain_current"]

    gate_voltage = table["gate_voltage"].to_numpy(dtype=float)
    drain_current = np.abs(table["drain_current"].to_numpy(dtype=float)) / device_width_um

    order = np.argsort(gate_voltage)
    gate_voltage = gate_voltage[order]
    drain_current = drain_current[order]

    gate_voltage, unique_indices = np.unique(gate_voltage, return_index=True)
    drain_current = drain_current[unique_indices]

    id_at_3v = np.interp(evaluation_vgs, gate_voltage, drain_current)

    mesh_curves[mesh_name] = {
        "gate_voltage": gate_voltage,
        "drain_current": drain_current,
        "id_at_3v": id_at_3v,
    }

reference_id = mesh_curves["Interface refinement = 0.3 nm"]["id_at_3v"]
coarse_id = mesh_curves["No interface refinement"]["id_at_3v"]

summary_rows = []
for mesh_name, curve in mesh_curves.items():
    pct_vs_finest = ((curve["id_at_3v"] - reference_id) / reference_id) * 100.0
    pct_vs_coarse = ((curve["id_at_3v"] - coarse_id) / coarse_id) * 100.0
    summary_rows.append(
        {
            "Mesh": mesh_name,
            "ID at VGS=3V (µA/µm)": curve["id_at_3v"] * 1e6,
            "Change vs 0.3 nm (%)": pct_vs_finest,
            "Change vs No ref (%)": pct_vs_coarse,
        }
    )

figure_mesh, axis_mesh = plt.subplots(figsize=(8, 5))

for mesh_name, curve in mesh_curves.items():
    axis_mesh.plot(
        curve["gate_voltage"],
        curve["drain_current"] * 1e6,
        linewidth=1.8,
        label=f"{mesh_name} ($I_D$(3V) = {curve['id_at_3v'] * 1e6:.1f} µA/µm)",
    )

axis_mesh.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
axis_mesh.set_ylabel("Drain current $I_D$ (µA/µm)")
axis_mesh.set_title("Mesh Convergence Study ($I_D$ vs $V_{GS}$)")
axis_mesh.set_ylim(bottom=0)
axis_mesh.grid(True, alpha=0.3)
axis_mesh.legend()

figure_mesh.tight_layout()
figure_mesh.savefig("E4_mesh_study.png", dpi=300)

summary_table = pd.DataFrame(summary_rows)
summary_table.to_csv("E4_summary.csv", index=False)
print(summary_table.round(3).to_string(index=False))

plt.show()
