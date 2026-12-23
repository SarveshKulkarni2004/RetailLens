import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd


def dashboard(p, m, folder):
    ink, teal, orange = "#142d46", "#08776e", "#c34521"
    plt.rcParams.update({"text.color": ink, "axes.spines.top": False,
        "axes.spines.right": False, "axes.spines.left": False,
        "axes.spines.bottom": False, "xtick.color": ink, "ytick.color": ink})
    fig = plt.figure(figsize=(12, 7), facecolor="#f4f7fa")
    fig.text(.05, .92, "Retail sales and returns", fontsize=24, weight="bold")
    fig.text(.05, .865, "SIMULATED ORDERS    /    JAN - JUN 2026    /    AMOUNTS IN INR", fontsize=10)
    for i, (label, value) in enumerate([("Orders", p.orders.sum()),
            ("Gross sales", p.gross.sum()), ("Refunds", p.refunds.sum()),
            ("Net sales", p.net.sum())]):
        x = .05 + .24*i
        fig.text(x, .775, label, fontsize=12)
        fig.text(x, .708, f"{value:,}", fontsize=21, weight="bold",
                 color=[ink, ink, orange, teal][i])

    # Show both metrics in the same product order.
    for x, field, title, color in [(.15, "net", "Net sales by product", teal),
                                   (.65, "return_pct", "Share of orders returned", orange)]:
        ax = fig.add_axes([x, .365, .31, .235], facecolor="none")
        bars = ax.barh(p["product"], p[field], color=color, height=.58)
        ax.invert_yaxis()
        ax.set_title(title, loc="left", pad=12, weight="bold")
        ax.set_xlim(0, p[field].max()*1.34)
        ax.set_xticks([])
        ax.tick_params(length=0, pad=8)
        labels = [f"{v:,}" if field == "net" else f"{v:.1f}%" for v in p[field]]
        ax.bar_label(bars, labels, padding=6)

    ax = fig.add_axes([.065, .08, .87, .16], facecolor="none")
    ax.set_title("Monthly net sales", loc="left", pad=9, weight="bold")
    months = pd.to_datetime(m.index).strftime("%b")
    ax.plot(months, m.net, "o-", color=teal, linewidth=2.5)
    ax.set_ylim(m.net.min()*.94, m.net.max()*1.12)
    ax.set_yticks([])
    ax.tick_params(length=0)
    for month, value in zip(months, m.net):
        ax.annotate(f"{value:,}", (month, value), xytext=(0, 10),
                    textcoords="offset points", ha="center")
    fig.savefig(folder / "dashboard.png", dpi=150)
    plt.close(fig)
