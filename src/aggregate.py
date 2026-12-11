"""Turn the person-level export into one row per accident."""
import pandas as pd

# Columns that describe the accident itself: identical on every row of one accident.
ACCIDENT_COLUMNS = [
    "district", "cadastre", "x_sjtsk", "y_sjtsk",
    "date", "year", "month", "weekday", "hour", "time_hhmm",
    "road_type", "location_type", "position_on_road", "road_surface", "weather",
    "visibility", "view_obstruction",
    "collision_type", "main_cause", "detailed_cause", "fault",
    "alcohol_culprit", "alcohol_level",
    "damage_total_czk",                 # outcome, kept for analysis, NOT a predictor
    "severity",                         # the class
]

# Columns that restate the class. Never predictors.
LEAKAGE_COLUMNS = [
    "n_light_injuries", "n_severe_injuries", "n_killed",
    "flag_light_injury", "flag_severe_injury", "flag_death",
    "person_injury", "days_to_death", "death_after",
]

# Join debris, duplicates and uncoded fields.
JUNK_COLUMNS = [
    "OBJECTID", "OBJECTID.1", "TARGET_FID", "TARGET_FID.1", "Join_Count", "Join_Count.1",
    "GlobalID", "mestska_cast", "mesic_t", "den", "e", "d", "p48a", "p59d", "ovlivneni_ridice",
    "day_night",                        # wrong for unknown hours; recomputed in Module 2
]


def aggregate(df: pd.DataFrame) -> pd.DataFrame:
    """df = translated person-level table. Returns one row per accident."""
    g = df.groupby("accident_id")

    acc = g[ACCIDENT_COLUMNS].first()

    # Derived from the people and vehicles involved
    acc["n_persons"] = g.size()
    acc["n_vehicles"] = g["vehicle_id"].nunique()
    acc["pedestrian_involved"] = g["vehicle_type"].apply(lambda s: (s == "pedestrian").any())
    acc["any_unbelted"] = g["protection"].apply(
        lambda s: (s == "nepřipoutaný bezpečnostními pásy").any())

    # Vehicle 1 is the vehicle of the party at fault in Police ČR records.
    v1 = df[df["vehicle_id"] == 1].drop_duplicates("accident_id").set_index("accident_id")
    acc["vehicle_type"] = v1["vehicle_type"]
    d1 = df[(df["vehicle_id"] == 1) & (df["person_role"] == "driver")]
    d1 = d1.drop_duplicates("accident_id").set_index("accident_id")
    acc["driver_age"] = d1["age"]
    acc["driver_sex"] = d1["sex"]
    acc["driver_condition"] = d1["driver_condition"]

    return acc.reset_index()
