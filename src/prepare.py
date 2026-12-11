"""Cleaning and feature construction for the accident-level table (Module 2)."""
import numpy as np
import pandas as pd

ALCOHOL_BAND = {            # ordinal: 0 = none ... 6 = 1.5‰ and more
    "Ne": 0,
    "Ano, obsah alkoholu v krvi do 0,24 ‰": 1,
    "Ano, obsah alkoholu v krvi od 0,24‰ do 0,5‰": 2,
    "Ano, obsah alkoholu v krvi od 0,5‰ do 0,8‰": 3,
    "Ano, obsah alkoholu v krvi od 0,8‰ do 1,0‰": 4,
    "Ano, obsah alkoholu v krvi od 1,0‰ do 1,5‰": 5,
    "Ano, obsah alkoholu v krvi 1,5‰ a více": 6,
    # "Nezjišťován", "Pod vlivem drog", "Pod vlivem alkoholu a drog" -> NaN (not an alcohol band)
}

LOCATION = {
    "žádné nebo žádné z uvedených": "none", "parkoviště přiléhající ke komunikaci": "parking_lot",
    "přechod pro chodce": "crossing", "v blízkosti přechodu pro chodce (do vzdálenosti 20 m)": "near_crossing",
    "most, nadjezd, podjezd, tunel": "bridge_tunnel",
    "zastávka autobusu, trolejbusu, tramvaje s\xa0nástup. ostrůvkem": "transit_stop_island",
    "zastávka tramvaje, autobusu, trolejbusu bez nástup. ostrůvku": "transit_stop",
    "výjezd z parkoviště, lesní cesty apod. (pol.36=7,8)": "exit_from_parking",
    "čerpadlo pohonných hmot": "petrol_station",
    "železniční přejezd nezabezpečený závorami ani světelným výstražným zařízením": "rail_crossing",
    "železniční přejezd zabezpečený": "rail_crossing",
}

POSITION = {
    "na jízdním pruhu": "lane", "žádné z uvedenýc": "none", "na chodníku nebo ostrůvku": "pavement",
    "mimo komunikaci": "off_road", "na krajnici": "shoulder", "na kolejích tramvaje": "tram_tracks",
    "na odstavném pruhu": "lay_by", "na odbočovacím, připojovacím pruhu": "turn_lane",
    "na stezce pro cyklisty": "cycle_path", "na pruhu pro pomalá vozidla": "slow_lane",
}

SEASON = {12: "winter", 1: "winter", 2: "winter", 3: "spring", 4: "spring", 5: "spring",
          6: "summer", 7: "summer", 8: "summer", 9: "autumn", 10: "autumn", 11: "autumn"}


def time_of_day(h):
    if pd.isna(h):
        return "unknown"
    if 6 <= h < 12:
        return "morning"
    if 12 <= h < 18:
        return "afternoon"
    if 18 <= h < 22:
        return "evening"
    return "night"


def prepare(acc: pd.DataFrame, rare_threshold: float = 0.01) -> pd.DataFrame:
    """acc = output of aggregate(). Returns the cleaned accident table."""
    df = acc.copy()

    # --- 1. Disguised missing values -------------------------------------
    df["time_unknown"] = df["hour"] == 25
    df.loc[df["hour"] == 25, "hour"] = np.nan
    df["time_of_day"] = df["hour"].apply(time_of_day)

    # --- 2. Structural missing: no driver record (hit and run etc.) ------
    df["driver_known"] = df["driver_age"].notna()
    df["driver_sex"] = (df["driver_sex"]
                        .replace({"boy_under_15": "male", "girl_under_15": "female"})
                        .fillna("unknown"))
    df["driver_condition"] = df["driver_condition"].fillna("unknown")
    df["vehicle_type"] = df["vehicle_type"].fillna("unknown")
    df["location_type"] = df["location_type"].map(LOCATION).fillna("none")
    df["position_on_road"] = df["position_on_road"].map(POSITION).fillna("none")

    # --- 3. Ordinal encoding of alcohol level ----------------------------
    df["alcohol_band"] = df["alcohol_level"].map(ALCOHOL_BAND)      # NaN when not tested / drugs
    df["drugs"] = df["alcohol_level"].str.contains("drog", na=False)

    # --- 4. Grouping rare categories --------------------------------------
    df["view_obstructed"] = df["view_obstruction"] != "dobré"
    for col in ["detailed_cause", "vehicle_type", "road_surface", "weather"]:
        freq = df[col].value_counts(normalize=True)
        rare = freq[freq < rare_threshold].index
        df[col] = df[col].where(~df[col].isin(rare), "other")

    # --- 5. Derived attributes -------------------------------------------
    df["weekend"] = df["weekday"].isin(["Sat", "Sun"])
    df["season"] = df["month"].map(SEASON)
    df["night"] = df["visibility"].str.startswith("night")

    # --- 6. Drop what we no longer need ----------------------------------
    df = df.drop(columns=["cadastre", "date", "time_hhmm", "alcohol_level", "view_obstruction"])

    # Booleans as 0/1 so every library is happy
    for col in df.select_dtypes("bool").columns:
        df[col] = df[col].astype(int)
    return df


# Final feature roles (used by the encoding pipeline in Lesson 2.2)
TARGET = "severity"
NOT_FEATURES = ["accident_id", "damage_total_czk", TARGET]          # key, post-hoc outcome, class
NUMERIC = ["hour", "driver_age", "n_persons", "n_vehicles", "alcohol_band", "year", "x_sjtsk", "y_sjtsk"]
BINARY = ["time_unknown", "driver_known", "drugs", "view_obstructed", "weekend", "night",
          "pedestrian_involved", "any_unbelted"]
NOMINAL = ["district", "weekday", "month", "season", "time_of_day", "road_type", "location_type",
           "position_on_road", "road_surface", "weather", "visibility", "collision_type",
           "main_cause", "detailed_cause", "fault", "alcohol_culprit", "vehicle_type",
           "driver_sex", "driver_condition"]
