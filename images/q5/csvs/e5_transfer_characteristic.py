import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

drain_voltage_files = {
    0.05: "0.05volt.csv",
    0.4: "0.4volt.csv",
}

device_width_um = 1.0

transfer_curves = {}
summary_rows = []

for drain_voltage, file_name in drain_voltage_files.items():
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

    transconductance = np.gradient(drain_current, gate_voltage)
    peak_index = np.argmax(transconductance)
    peak_gm = transconductance[peak_index]
    peak_vgs = gate_voltage[peak_index]
    peak_id = drain_current[peak_index]
    vth = peak_vgs - (peak_id / peak_gm)

    subthreshold_mask = (gate_voltage >= 0) & (gate_voltage < vth) & (drain_current > 0)
    sub_vgs = gate_voltage[subthreshold_mask]
    sub_log_id = np.log10(drain_current[subthreshold_mask])
    local_slopes = np.gradient(sub_log_id, sub_vgs)
    steep_mask = local_slopes >= 0.75 * np.max(local_slopes)
    slope, intercept = np.polyfit(sub_vgs[steep_mask], sub_log_id[steep_mask], 1)
    subthreshold_slope_mv_dec = 1000.0 / slope

    transfer_curves[drain_voltage] = {
        "gate_voltage": gate_voltage,
        "drain_current": drain_current,
        "peak_gm": peak_gm,
        "peak_vgs": peak_vgs,
        "peak_id": peak_id,
        "vth": vth,
        "subthreshold_slope": subthreshold_slope_mv_dec,
    }

    summary_rows.append(
        {
            "VDS (V)": drain_voltage,
            "VTH (V)": vth,
            "Peak gm (µS/µm)": peak_gm * 1e6 / device_width_um,
            "Subthreshold Slope (mV/dec)": subthreshold_slope_mv_dec,
        }
    )

figure_transfer, (axis_linear, axis_log) = plt.subplots(1, 2, figsize=(13, 5))

for drain_voltage, curve in transfer_curves.items():
    curve_label = f"$V_{{DS}}$ = {drain_voltage} V"

    line_plot = axis_linear.plot(
        curve["gate_voltage"],
        curve["drain_current"] * 1e6 / device_width_um,
        linewidth=1.8,
        label=f"{curve_label} ($V_{{TH}}$ = {curve['vth']:.3f} V)",
    )
    line_color = line_plot[0].get_color()

    tangent_vgs = np.linspace(curve["vth"], min(curve["gate_voltage"].max(), curve["peak_vgs"] + 0.3), 50)
    tangent_id = curve["peak_id"] + curve["peak_gm"] * (tangent_vgs - curve["peak_vgs"])
    axis_linear.plot(
        tangent_vgs,
        tangent_id * 1e6 / device_width_um,
        linestyle="--",
        linewidth=1.2,
        color=line_color,
    )

    positive_mask = curve["drain_current"] > 0
    axis_log.semilogy(
        curve["gate_voltage"][positive_mask],
        curve["drain_current"][positive_mask] / device_width_um,
        linewidth=1.8,
        color=line_color,
        label=f"{curve_label} (SS = {curve['subthreshold_slope']:.1f} mV/dec)",
    )

axis_linear.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
axis_linear.set_ylabel("Drain current $I_D$ (µA/µm)")
axis_linear.set_title("(a) Transfer characteristics — Linear scale")
axis_linear.set_ylim(bottom=0)
axis_linear.grid(True, alpha=0.3)
axis_linear.legend()

axis_log.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
axis_log.set_ylabel("Drain current $I_D$ (A/µm)")
axis_log.set_title("(b) Transfer characteristics — Logarithmic scale")
axis_log.grid(True, which="both", alpha=0.3)
axis_log.legend()

figure_transfer.tight_layout()
figure_transfer.savefig("E5_transfer_characteristics.png", dpi=300)

summary_table = pd.DataFrame(summary_rows)
summary_table.to_csv("E5_summary.csv", index=False)
print(summary_table.round(4).to_string(index=False))

plt.show()
