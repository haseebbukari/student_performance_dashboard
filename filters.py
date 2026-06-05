import pandas as pd


def apply_filters(
    df: pd.DataFrame,
    gender: str = "All",
    ethnicity: list = None,
    edu: str = "All",
    lunch: str = "All",
    prep: str = "All",
    math_range: tuple = (0, 100),
    avg_range: tuple = (0.0, 100.0),
    search_text: str = ""
) -> pd.DataFrame:
    """
    Apply all sidebar filters to the dataframe.
    All charts update dynamically based on this filtered df.
    """
    filtered = df.copy()

    # 1. Category Filter – Gender
    if gender != "All":
        filtered = filtered[filtered["gender"] == gender]

    # 2. Multi-Select Filter – Race/Ethnicity
    if ethnicity:
        filtered = filtered[filtered["race_ethnicity"].isin(ethnicity)]

    # 3. Category Filter – Parental Education
    if edu != "All":
        filtered = filtered[filtered["parental_level_of_education"] == edu]

    # 4. Category Filter – Lunch
    if lunch != "All":
        filtered = filtered[filtered["lunch"] == lunch]

    # 5. Category Filter – Test Preparation
    if prep != "All":
        filtered = filtered[filtered["test_preparation_course"] == prep]

    # 6. Numerical Range Slider – Math Score
    filtered = filtered[
        (filtered["math_score"] >= math_range[0]) &
        (filtered["math_score"] <= math_range[1])
    ]

    # 7. Numerical Range Slider – Average Score
    filtered = filtered[
        (filtered["average_score"] >= avg_range[0]) &
        (filtered["average_score"] <= avg_range[1])
    ]

    # 8. Search / Text Filter – Parental Education keyword
    if search_text.strip():
        filtered = filtered[
            filtered["parental_level_of_education"]
            .str.lower()
            .str.contains(search_text.strip().lower(), na=False)
        ]

    return filtered
