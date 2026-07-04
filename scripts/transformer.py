import pandas as pd


def clean_columns(df):
    df.columns = (
        df.columns
        .str.strip()
        .str.replace(" ", "", regex=False)
        .str.replace("-", "", regex=False)
        .str.replace("/", "", regex=False)
    )
    return df


def rename_columns(df):
    rename_map = {
        "ApplicationID": "ApplicationId",
        "From": "InterviewFrom",
        "To": "InterviewTo"
    }

    return df.rename(columns=rename_map)


def clean_data(df):

    # Replace NaN with None temporarily
    df = df.where(pd.notnull(df), None)

    if "CandidateId" in df.columns:
        df["CandidateId"] = pd.to_numeric(
            df["CandidateId"],
            errors="coerce"
        )

    if "Age" in df.columns:
        df["Age"] = pd.to_numeric(
            df["Age"],
            errors="coerce"
        )

    return df


def convert_dates(df):

    if "CreatedTime" in df.columns:

        sample = str(df["CreatedTime"].dropna().iloc[0])

        if "-" in sample:
            df["CreatedTime"] = pd.to_datetime(
                df["CreatedTime"],
                format="%Y-%m-%d %H:%M:%S",
                errors="coerce"
            )
        else:
            df["CreatedTime"] = pd.to_datetime(
                df["CreatedTime"],
                format="%d/%m/%Y %I:%M %p",
                errors="coerce"
            )

    if "DateOpened" in df.columns:
        df["DateOpened"] = pd.to_datetime(
            df["DateOpened"],
            format="%d/%m/%Y",
            errors="coerce"
        )

    if "InterviewFrom" in df.columns:
        df["InterviewFrom"] = pd.to_datetime(
            df["InterviewFrom"],
            format="%d/%m/%Y %I:%M %p",
            errors="coerce"
        )

    if "InterviewTo" in df.columns:
        df["InterviewTo"] = pd.to_datetime(
            df["InterviewTo"],
            format="%d/%m/%Y %I:%M %p",
            errors="coerce"
        )

    return df