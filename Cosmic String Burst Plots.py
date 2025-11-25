import numpy as np
import matplotlib.pyplot as plt

A_peak = 1e-12
t0 = 55200  # days
noise_std_dev = 1.0  # microseconds
W_values = [1000, 4000]  # days

def calculate_waveform(t, t0, W, A_peak):
    Afit = A_peak / (W / 2)**(1/3)
    time_diff = np.abs(t - t0)
    waveform = np.zeros_like(t, dtype=float)
    mask = time_diff <= W / 2
    waveform[mask] = Afit * (time_diff[mask]**(1/3) - (W / 2)**(1/3))
    return waveform

fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharex=True)
fig.tight_layout(pad=4.0)

for i, W in enumerate(W_values):
    t_plot = np.linspace(54000, 56000, 500)
    ax_wf = axes[i]
    waveform_vals = calculate_waveform(t_plot, t0, W, A_peak)
    ax_wf.plot(t_plot, waveform_vals, color='black')
    ax_wf.set_ylabel("Amplitude", fontsize=12)
    ax_wf.set_title("Time domain Waveform", loc='left', fontsize=14, weight='bold')
    ax_wf.text(0.1, 0.1, f"W = {W:,} days",
               transform=ax_wf.transAxes, fontsize=12)
    ax_wf.grid(True, linestyle=':', alpha=0.6)
    ax_wf.tick_params(axis='y', labelsize=10)
    ax_wf.ticklabel_format(style='sci', axis='y', scilimits=(0, 0))

axes[0].set_ylim(-1e-12, 0.1e-12)
axes[1].set_ylim(-1e-12, 0.1e-12)
axes[1].set_xlabel("MJD [days]", fontsize=12)
axes[0].set_xlabel("MJD [days]", fontsize=12)

plt.show()
