import matplotlib.pyplot as plt
import matplotlib
import seaborn as sns
import pandas as pd
import numpy as np

# ── Global Style ──────────────────────────────────────────────────────────────
DARK_BG   = "#0f1117"
CARD_BG   = "#1e2130"
ACCENT    = "#4f8bf9"
PALETTE   = ["#4f8bf9", "#48bb78", "#ed8936", "#9f7aea", "#fc8181", "#76e4f7"]
GRID_CLR  = "#2a2f45"
TEXT_CLR  = "#e2e8f0"

def _base_style(fig, ax, title, xlabel="", ylabel=""):
    """Apply consistent dark theme to a single-axis figure."""
    fig.patch.set_facecolor(DARK_BG)
    ax.set_facecolor(CARD_BG)
    ax.set_title(title, color=TEXT_CLR, fontsize=13, fontweight="bold", pad=12)
    ax.set_xlabel(xlabel, color="#a0aec0", fontsize=10)
    ax.set_ylabel(ylabel, color="#a0aec0", fontsize=10)
    ax.tick_params(colors="#a0aec0", labelsize=9)
    for spine in ax.spines.values():
        spine.set_edgecolor(GRID_CLR)
    ax.yaxis.grid(True, color=GRID_CLR, linestyle="--", linewidth=0.6, alpha=0.7)
    ax.set_axisbelow(True)
    return fig, ax


# ── 1. Pie Chart ──────────────────────────────────────────────────────────────
def plot_pie_chart(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    fig.patch.set_facecolor(DARK_BG)
    counts = df["gender"].value_counts()
    wedges, texts, autotexts = ax.pie(
        counts,
        labels=counts.index,
        autopct="%1.1f%%",
        colors=PALETTE[:len(counts)],
        startangle=140,
        wedgeprops={"edgecolor": DARK_BG, "linewidth": 2}
    )
    for t in texts:
        t.set_color(TEXT_CLR)
    for at in autotexts:
        at.set_color("#0f1117")
        at.set_fontweight("bold")
    ax.set_title("Gender Distribution", color=TEXT_CLR, fontsize=13, fontweight="bold")
    ax.legend(counts.index, loc="lower right", framealpha=0.2,
              labelcolor=TEXT_CLR, facecolor=CARD_BG)
    plt.tight_layout()
    return fig


# ── 2. Histogram ──────────────────────────────────────────────────────────────
def plot_histogram(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    ax.hist(df["average_score"], bins=20, color=ACCENT, edgecolor=DARK_BG, linewidth=0.8, alpha=0.9)
    _base_style(fig, ax, "Average Score Distribution", "Average Score", "Frequency")
    plt.tight_layout()
    return fig


# ── 3. Line Chart ─────────────────────────────────────────────────────────────
def plot_line_chart(df):
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    edu_order = [
        "some high school", "high school", "some college",
        "associate's degree", "bachelor's degree", "master's degree"
    ]
    present = [e for e in edu_order if e in df["parental_level_of_education"].values]
    grp = df.groupby("parental_level_of_education")[["math_score", "reading_score", "writing_score"]].mean()
    grp = grp.reindex([e for e in present if e in grp.index])

    for col, color, marker in zip(grp.columns, PALETTE[:3], ["o", "s", "^"]):
        ax.plot(grp.index, grp[col], color=color, marker=marker,
                linewidth=2.2, markersize=6, label=col.replace("_score", "").title())

    _base_style(fig, ax, "Avg Scores by Parental Education", "Education Level", "Score")
    ax.set_xticklabels(grp.index, rotation=25, ha="right", color="#a0aec0", fontsize=8)
    ax.legend(framealpha=0.2, facecolor=CARD_BG, labelcolor=TEXT_CLR, fontsize=9)
    plt.tight_layout()
    return fig


# ── 4. Bar Chart ──────────────────────────────────────────────────────────────
def plot_bar_chart(df):
    fig, ax = plt.subplots(figsize=(6.5, 4.2))
    grp = df.groupby("test_preparation_course")[["math_score", "reading_score", "writing_score"]].mean()
    x = np.arange(len(grp))
    width = 0.25
    for i, (col, color) in enumerate(zip(grp.columns, PALETTE[:3])):
        bars = ax.bar(x + i * width, grp[col], width, color=color,
                      label=col.replace("_score", "").title(), edgecolor=DARK_BG, linewidth=0.8)
    ax.set_xticks(x + width)
    ax.set_xticklabels(grp.index, color="#a0aec0")
    _base_style(fig, ax, "Scores by Test Preparation Course", "Preparation Status", "Avg Score")
    ax.legend(framealpha=0.2, facecolor=CARD_BG, labelcolor=TEXT_CLR, fontsize=9)
    plt.tight_layout()
    return fig


# ── 5. Scatter Plot ───────────────────────────────────────────────────────────
def plot_scatter_plot(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    genders = df["gender"].unique()
    for gender, color in zip(genders, PALETTE):
        sub = df[df["gender"] == gender]
        ax.scatter(sub["math_score"], sub["reading_score"],
                   color=color, alpha=0.6, s=30, label=gender.title(), edgecolors="none")
    _base_style(fig, ax, "Math vs Reading Score", "Math Score", "Reading Score")
    ax.legend(framealpha=0.2, facecolor=CARD_BG, labelcolor=TEXT_CLR, fontsize=9)
    plt.tight_layout()
    return fig


# ── 6. Box Plot ───────────────────────────────────────────────────────────────
def plot_box_plot(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    scores = [df["math_score"], df["reading_score"], df["writing_score"]]
    labels = ["Math", "Reading", "Writing"]
    bp = ax.boxplot(scores, labels=labels, patch_artist=True,
                    medianprops={"color": "#fc8181", "linewidth": 2},
                    whiskerprops={"color": "#a0aec0"},
                    capprops={"color": "#a0aec0"},
                    flierprops={"markerfacecolor": "#fc8181", "marker": "o", "markersize": 4, "alpha": 0.5})
    for patch, color in zip(bp["boxes"], PALETTE[:3]):
        patch.set_facecolor(color)
        patch.set_alpha(0.7)
    _base_style(fig, ax, "Score Distribution (Box Plot)", "Subject", "Score")
    plt.tight_layout()
    return fig


# ── 7. Heatmap ────────────────────────────────────────────────────────────────
def plot_heatmap(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    fig.patch.set_facecolor(DARK_BG)
    corr = df[["math_score", "reading_score", "writing_score", "average_score", "total_score"]].corr()
    mask = np.zeros_like(corr, dtype=bool)
    mask[np.triu_indices_from(mask, k=1)] = False
    sns.heatmap(
        corr, ax=ax, annot=True, fmt=".2f", cmap="YlOrRd",
        linewidths=0.5, linecolor=DARK_BG,
        annot_kws={"size": 9, "color": "#0f1117"},
        cbar_kws={"shrink": 0.8}
    )
    ax.set_facecolor(CARD_BG)
    ax.set_title("Feature Correlation Heatmap", color=TEXT_CLR, fontsize=13, fontweight="bold", pad=12)
    ax.tick_params(colors="#a0aec0", labelsize=8)
    plt.tight_layout()
    return fig


# ── 8. Area Chart ─────────────────────────────────────────────────────────────
def plot_area_chart(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    bins = pd.cut(df["average_score"], bins=10)
    grp = df.groupby(bins)[["math_score", "reading_score", "writing_score"]].mean()
    x = range(len(grp))
    labels = [str(i.left) + "-" + str(i.right) for i in grp.index]
    for col, color in zip(grp.columns, PALETTE[:3]):
        ax.fill_between(x, grp[col], alpha=0.45, color=color, label=col.replace("_score", "").title())
        ax.plot(x, grp[col], color=color, linewidth=1.5)
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=40, ha="right", fontsize=7, color="#a0aec0")
    _base_style(fig, ax, "Cumulative Score Trends (Area)", "Score Range", "Avg Subject Score")
    ax.legend(framealpha=0.2, facecolor=CARD_BG, labelcolor=TEXT_CLR, fontsize=9)
    plt.tight_layout()
    return fig


# ── 9. Count Plot ─────────────────────────────────────────────────────────────
def plot_count_plot(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    fig.patch.set_facecolor(DARK_BG)
    order = df["race_ethnicity"].value_counts().index
    sns.countplot(data=df, x="race_ethnicity", order=order, ax=ax, palette=PALETTE)
    _base_style(fig, ax, "Student Count by Ethnicity", "Race/Ethnicity", "Count")
    ax.set_xticklabels(ax.get_xticklabels(), rotation=20, ha="right", fontsize=9)
    plt.tight_layout()
    return fig


# ── 10. Violin Plot ───────────────────────────────────────────────────────────
def plot_violin_plot(df):
    fig, ax = plt.subplots(figsize=(5, 4.2))
    fig.patch.set_facecolor(DARK_BG)
    df_melt = df[["gender", "math_score", "reading_score", "writing_score"]].melt(
        id_vars="gender", var_name="Subject", value_name="Score"
    )
    df_melt["Subject"] = df_melt["Subject"].str.replace("_score", "").str.title()
    sns.violinplot(data=df_melt, x="Subject", y="Score", hue="gender",
                   split=True, palette=PALETTE[:2], ax=ax, inner="quartile",
                   linewidth=0.8)
    _base_style(fig, ax, "Score Distribution by Gender (Violin)", "Subject", "Score")
    ax.legend(title="Gender", framealpha=0.2, facecolor=CARD_BG,
              labelcolor=TEXT_CLR, fontsize=9, title_fontsize=9)
    plt.tight_layout()
    return fig
