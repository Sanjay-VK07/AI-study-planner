import pandas as pd


def export_plan_to_csv(plan):
    """
    Converts the weekly plan dictionary into a CSV file.
    Returns the filename so Streamlit can download it.
    """

    rows = []

    # Convert schedule into table rows
    for day, tasks in plan.items():
        for task, hrs in tasks:
            rows.append({
                "Day": day,
                "Task": task,
                "Hours": hrs
            })

    # Create DataFrame
    df = pd.DataFrame(rows)

    # Save CSV
    filename = "weekly_plan.csv"
    df.to_csv(filename, index=False)

    return filename
