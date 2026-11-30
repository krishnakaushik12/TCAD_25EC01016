import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

breakdown_files = {
    "Normal": "brkdwn.csv",
    "V_GS = 0.4 V": "brkdwn0.4.csv",
}

device_width_um = 1.0
breakdown_current_criterion = 1e-6

breakdown_curves = {}
summary_rows = []

for case_name, file_name in breakdown_files.items():
    table = pd.read_csv(file_name)
    table = table.iloc[:, :2]
    table.columns = ["drain_voltage", "drain_current"]

    drain_voltage = table["drain_voltage"].to_numpy(dtype=float)
    drain_current = np.abs(table["drain_current"].to_numpy(dtype=float)) / device_width_um

    order = np.argsort(drain_voltage)
    drain_voltage = drain_voltage[order]
    drain_current = drain_current[order]

    drain_voltage, unique_indices = np.unique(drain_voltage, return_index=True)
    drain_current = drain_current[unique_indices]

    cross_indices = np.where(drain_current >= breakdown_current_criterion)[0]
    if len(cross_indices) > 0 and cross_indices[0] > 0:
        idx = cross_indices[0]
        v_low, v_high = drain_voltage[idx - 1], drain_voltage[idx]
        i_low, i_high = drain_current[idx - 1], drain_current[idx]
        if i_low > 0 and i_high > 0:
            v_breakdown = np.interp(
                np.log10(breakdown_current_criterion),
                [np.log10(i_low), np.log10(i_high)],
                [v_low, v_high],
            )
        else:
            v_breakdown = np.interp(breakdown_current_criterion, [i_low, i_high], [v_low, v_high])
    else:
        v_breakdown = np.nan

    breakdown_curves[case_name] = {
        "drain_voltage": drain_voltage,
        "drain_current": drain_current,
        "v_breakdown": v_breakdown,
    }

    summary_rows.append(
        {
            "Case": case_name,
            "V_breakdown at 1e-6 A/um (V)": v_breakdown,
            "Max V_DS converged (V)": drain_voltage.max(),
            "Max I_D (A/um)": drain_current.max(),
        }
    )

figure_bv, (axis_linear, axis_log) = plt.subplots(1, 2, figsize=(13, 5))

for case_name, curve in breakdown_curves.items():
    v_bv = curve["v_breakdown"]
    label_text = f"{case_name} ($V_{{BV}}$ = {v_bv:.3f} V)" if np.isfinite(v_bv) else case_name

    line_plot = axis_linear.plot(
        curve["drain_voltage"],
        curve["drain_current"] * 1e6,
        linewidth=1.8,
        label=label_text,
    )
    line_color = line_plot[0].get_color()

    positive_mask = curve["drain_current"] > 0
    axis_log.semilogy(
        curve["drain_voltage"][positive_mask],
        curve["drain_current"][positive_mask],
        linewidth=1.8,
        color=line_color,
        label=label_text,
    )

    if np.isfinite(v_bv):
        axis_linear.plot(v_bv, breakdown_current_criterion * 1e6, marker="o", color=line_color)
        axis_log.plot(v_bv, breakdown_current_criterion, marker="o", color=line_color)

axis_linear.axhline(breakdown_current_criterion * 1e6, color="black", linestyle="--", linewidth=1.0, label="Criterion ($1\\ \\mu$A/µm)")
axis_log.axhline(breakdown_current_criterion, color="black", linestyle="--", linewidth=1.0, label="Criterion ($10^{-6}$ A/µm)")

axis_linear.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
axis_linear.set_ylabel("Drain current $I_D$ (µA/µm)")
axis_linear.set_title("(a) Breakdown characteristic — Linear scale")
axis_linear.grid(True, alpha=0.3)
axis_linear.legend()

axis_log.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
axis_log.set_ylabel("Drain current $I_D$ (A/µm)")
axis_log.set_title("(b) Breakdown characteristic — Logarithmic scale")
axis_log.grid(True, which="both", alpha=0.3)
axis_log.legend()

figure_bv.tight_layout()
figure_bv.savefig("E8_breakdown.png", dpi=300)

summary_table = pd.DataFrame(summary_rows)
summary_table.to_csv("E8_summary.csv", index=False)
print(summary_table.round(4).to_string(index=False))

plt.show()
