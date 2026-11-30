import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

device_width_um = 1.0
vds_eval = 0.4
breakdown_current_criterion = 1e-6

tox_cases = {
    "tox = 5 nm (default)": {
        "id_on": "a/Id_on/5nm_Vg_1.5.csv",
        "id_off": "a/Id_Off/5nm_Vg_0.csv",
        "vth": "a/Vth/5nm.csv",
        "bv": "a/V_brkdwn/5nm.csv",
    },
    "tox = r nm": {
        "id_on": "a/Id_on/rnm_Vg_1.5.csv",
        "id_off": "a/Id_Off/rnm_Vg_0.csv",
        "vth": "a/Vth/rnm.csv",
        "bv": "a/V_brkdwn/rnm.csv",
    },
}

qf_cases = {
    "Qf = 0 (default)": {
        "id_on": "b/Id_on/qf_0.csv",
        "id_off": "b/Id_Off/qf_0.csv",
        "vth": "b/Vth/qf_0.csv",
        "bv": "b/V_brkdwn/qf_0.csv",
    },
    "Qf = r": {
        "id_on": "b/Id_on/qf_r.csv",
        "id_off": "b/Id_Off/qf_r.csv",
        "vth": "b/Vth/qf_r.csv",
        "bv": "b/V_brkdwn/qf_r.csv",
    },
}

experiments = [
    ("E10_1_tox", "Gate Oxide Thickness Variation ($t_{ox}$)", tox_cases),
    ("E10_2_Qf", "Fixed Oxide Charge Variation ($Q_f$)", qf_cases),
]

for prefix, title_text, case_dict in experiments:
    idvg_curves = {}
    idvd_curves = {}
    summary_rows = []

    for case_label, files in case_dict.items():
        table_on = pd.read_csv(files["id_on"]).iloc[:, :2]
        table_on.columns = ["drain_voltage", "drain_current"]
        vds_on = table_on["drain_voltage"].to_numpy(dtype=float)
        id_on_curve = np.abs(table_on["drain_current"].to_numpy(dtype=float)) / device_width_um
        order_on = np.argsort(vds_on)
        vds_on = vds_on[order_on]
        id_on_curve = id_on_curve[order_on]
        vds_on, unique_on = np.unique(vds_on, return_index=True)
        id_on_curve = id_on_curve[unique_on]
        id_on_value = np.interp(vds_eval, vds_on, id_on_curve)

        idvd_curves[case_label] = {
            "drain_voltage": vds_on,
            "drain_current": id_on_curve,
        }

        table_off = pd.read_csv(files["id_off"]).iloc[:, :2]
        table_off.columns = ["drain_voltage", "drain_current"]
        vds_off = table_off["drain_voltage"].to_numpy(dtype=float)
        id_off_curve = np.abs(table_off["drain_current"].to_numpy(dtype=float)) / device_width_um
        order_off = np.argsort(vds_off)
        vds_off = vds_off[order_off]
        id_off_curve = id_off_curve[order_off]
        vds_off, unique_off = np.unique(vds_off, return_index=True)
        id_off_curve = id_off_curve[unique_off]
        id_off_value = np.interp(vds_eval, vds_off, id_off_curve)

        table_vth = pd.read_csv(files["vth"]).iloc[:, :2]
        table_vth.columns = ["gate_voltage", "drain_current"]
        gate_voltage = table_vth["gate_voltage"].to_numpy(dtype=float)
        id_vg_curve = np.abs(table_vth["drain_current"].to_numpy(dtype=float)) / device_width_um
        order_vg = np.argsort(gate_voltage)
        gate_voltage = gate_voltage[order_vg]
        id_vg_curve = id_vg_curve[order_vg]
        gate_voltage, unique_vg = np.unique(gate_voltage, return_index=True)
        id_vg_curve = id_vg_curve[unique_vg]

        transconductance = np.gradient(id_vg_curve, gate_voltage)
        peak_index = np.argmax(transconductance)
        vth_value = gate_voltage[peak_index] - (id_vg_curve[peak_index] / transconductance[peak_index])

        idvg_curves[case_label] = {
            "gate_voltage": gate_voltage,
            "drain_current": id_vg_curve,
        }

        table_bv = pd.read_csv(files["bv"]).iloc[:, :2]
        table_bv.columns = ["drain_voltage", "drain_current"]
        bv_voltage = table_bv["drain_voltage"].to_numpy(dtype=float)
        bv_current = np.abs(table_bv["drain_current"].to_numpy(dtype=float)) / device_width_um
        order_bv = np.argsort(bv_voltage)
        bv_voltage = bv_voltage[order_bv]
        bv_current = bv_current[order_bv]
        bv_voltage, unique_bv = np.unique(bv_voltage, return_index=True)
        bv_current = bv_current[unique_bv]

        cross_indices = np.where(bv_current >= breakdown_current_criterion)[0]
        if len(cross_indices) > 0 and cross_indices[0] > 0:
            idx = cross_indices[0]
            v_low, v_high = bv_voltage[idx - 1], bv_voltage[idx]
            i_low, i_high = bv_current[idx - 1], bv_current[idx]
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

        summary_rows.append(
            {
                "Case": case_label,
                "ID,on (A/um)": id_on_value,
                "ID,off (A/um)": id_off_value,
                "VTH (V)": vth_value,
                "Vbreakdown (V)": v_breakdown,
            }
        )

    figure_idvg, (axis_lin, axis_log) = plt.subplots(1, 2, figsize=(13, 5))
    for case_label, curve in idvg_curves.items():
        axis_lin.plot(
            curve["gate_voltage"],
            curve["drain_current"] * 1e6,
            linewidth=1.8,
            label=case_label,
        )
        positive_mask = curve["drain_current"] > 0
        axis_log.semilogy(
            curve["gate_voltage"][positive_mask],
            curve["drain_current"][positive_mask],
            linewidth=1.8,
            label=case_label,
        )

    axis_lin.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
    axis_lin.set_ylabel("Drain current $I_D$ (µA/µm)")
    axis_lin.set_title(f"{title_text} — $I_D$ vs $V_{{GS}}$ (Linear)")
    axis_lin.set_ylim(bottom=0)
    axis_lin.grid(True, alpha=0.3)
    axis_lin.legend()

    axis_log.set_xlabel("Gate-to-source voltage $V_{GS}$ (V)")
    axis_log.set_ylabel("Drain current $I_D$ (A/µm)")
    axis_log.set_title(f"{title_text} — $I_D$ vs $V_{{GS}}$ (Log)")
    axis_log.grid(True, which="both", alpha=0.3)
    axis_log.legend()

    figure_idvg.tight_layout()
    figure_idvg.savefig(f"{prefix}_IdVg.png", dpi=300)

    figure_idvd, axis_idvd = plt.subplots(figsize=(7, 5))
    for case_label, curve in idvd_curves.items():
        axis_idvd.plot(
            curve["drain_voltage"],
            curve["drain_current"] * 1e6,
            linewidth=1.8,
            label=case_label,
        )

    axis_idvd.set_xlabel("Drain-to-source voltage $V_{DS}$ (V)")
    axis_idvd.set_ylabel("Drain current $I_D$ (µA/µm)")
    axis_idvd.set_title(f"{title_text} — $I_D$ vs $V_{{DS}}$ ($V_{{GS}}$ = 1.5 V)")
    axis_idvd.set_ylim(bottom=0)
    axis_idvd.grid(True, alpha=0.3)
    axis_idvd.legend()

    figure_idvd.tight_layout()
    figure_idvd.savefig(f"{prefix}_IdVd.png", dpi=300)

    summary_table = pd.DataFrame(summary_rows)
    summary_table.to_csv(f"{prefix}_summary.csv", index=False)
    print(f"\n{prefix}:")
    print(summary_table.to_string(index=False))

plt.show()