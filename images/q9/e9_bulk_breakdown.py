import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

breakdown_file = "brk_down_bulk.csv"

device_width_um = 1.0
breakdown_current_criterion = 1e-6

table = pd.read_csv(breakdown_file)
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

figure_bv, (axis_linear, axis_log) = plt.subplots(1, 2, figsize=(13, 5))

label_text = f"Grounded bulk ($V_{{BV}}$ = {v_breakdown:.3f} V)" if np.isfinite(v_breakdown) else "Grounded bulk"

axis_linear.plot(
    drain_voltage,
    drain_current * 1e6,
    linewidth=1.8,
    label=label_text,
)
positive_mask = drain_current > 0
axis_log.semilogy(
    drain_voltage[positive_mask],
    drain_current[positive_mask],
    linewidth=1.8,
    label=label_text,
)

if np.isfinite(v_breakdown):
    axis_linear.plot(v_breakdown, breakdown_current_criterion * 1e6, marker="o", color="red")
    axis_log.plot(v_breakdown, breakdown_current_criterion, marker="o", color="red")

axis_linear.axhline(breakdown_current_criterion * 1e6, color="black", linestyle="--", linewidth=1.0, label="Criterion ($1\\ \\mu$A/µm)")
axis_log.axhline(breakdown_current_criterion, color="black", linestyle="--", linewidth=1.0, label="Criterion ($10^{-6}$ A/µm)")

axis_linear.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
axis_linear.set_ylabel("Drain current $I_D$ (µA/µm)")
axis_linear.set_title("(a) Grounded-bulk breakdown — Linear scale")
axis_linear.grid(True, alpha=0.3)
axis_linear.legend()

axis_log.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
axis_log.set_ylabel("Drain current $I_D$ (A/µm)")
axis_log.set_title("(b) Grounded-bulk breakdown — Logarithmic scale")
axis_log.grid(True, which="both", alpha=0.3)
axis_log.legend()

figure_bv.tight_layout()
figure_bv.savefig("E9_bulk_breakdown.png", dpi=300)

summary_table = pd.DataFrame(
    [
        {
            "Case": "E9: Grounded bulk (V_bulk = 0 V)",
            "V_breakdown at 1e-6 A/um (V)": v_breakdown,
            "Max V_DS converged (V)": drain_voltage.max(),
            "Max I_D (A/um)": drain_current.max(),
        }
    ]
)
summary_table.to_csv("E9_summary.csv", index=False)
print(summary_table.round(4).to_string(index=False))

plt.show()
