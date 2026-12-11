"""English names for the Brno accident dataset (Police ČR via data.brno.cz)."""

COLUMNS = {
    "id_nehody": "accident_id", "id_vozidla": "vehicle_id",
    "datum": "date", "rok": "year", "mesic": "month", "den_v_tydnu": "weekday",
    "hodina": "hour", "cas": "time_hhmm", "doba": "day_night",
    "zuj": "district", "katastr": "cadastre", "x": "x_sjtsk", "y": "y_sjtsk",
    "druh_komun": "road_type", "misto_nehody": "location_type", "situovani": "position_on_road",
    "stav_vozovky": "road_surface", "povetrnostni_podm": "weather", "viditelnost": "visibility",
    "rozhled": "view_obstruction",
    "srazka": "collision_type", "hlavni_pricina": "main_cause", "pricina": "detailed_cause",
    "zavineni": "fault", "alkohol_vinik": "alcohol_culprit", "alkohol": "alcohol_level",
    "druh_vozidla": "vehicle_type", "druh_pohonu": "fuel", "pneumatiky": "tyres",
    "osoba": "person_role", "pohlavi": "sex", "vek": "age", "rok_nar": "birth_year",
    "stav_ridic": "driver_condition", "ozn_osoba": "protection", "nasledek": "person_injury",
    "chovani_chodce": "pedestrian_behaviour", "stav_chodce": "pedestrian_condition",
    "kategorie_chodce": "pedestrian_category", "alkohol_chodec": "pedestrian_alcohol",
    "drogy_chodec": "pedestrian_drugs", "reflexni_prvky": "reflective_elements",
    "osobni_prepravnik": "personal_transporter",
    "nasledky": "severity", "lehce_zran_os": "n_light_injuries", "tezce_zran_os": "n_severe_injuries",
    "usmrceno_os": "n_killed", "hmotna_skoda": "damage_total_czk", "skoda_vozidlo": "damage_vehicle_czk",
    "lz": "flag_light_injury", "tz": "flag_severe_injury", "smrt": "flag_death",
    "smrt_dny": "days_to_death", "smrt_po": "death_after",
}

VALUES = {
    "severity": {"nehoda pouze s hmotnou škodou": "property_only",
                 "nehoda s následky na životě nebo zdraví": "injury"},
    "day_night": {"den": "day", "noc": "night"},
    "weekday": {"pondělí": "Mon", "úterý": "Tue", "středa": "Wed", "čtvrtek": "Thu",
                "pátek": "Fri", "sobota": "Sat", "neděle": "Sun"},
    "alcohol_culprit": {"ano": "yes", "ne": "no", "nezjišťováno": "not_tested"},
    "sex": {"muž": "male", "žena": "female", "chlapec (do 15 let)": "boy_under_15", "dívka (do 15 let)": "girl_under_15"},
    "collision_type": {
        "srážka s jedoucím nekolejovým vozidlem": "moving_vehicle",
        "srážka s vozidlem zaparkovaným, odstaveným": "parked_vehicle",
        "srážka s pevnou překážkou": "fixed_obstacle",
        "srážka s chodcem": "pedestrian",
        "srážka s tramvají": "tram", "srážka s vlakem": "train",
        "srážka s lesní zvěří": "wild_animal", "srážka s domácím zvířetem": "domestic_animal",
        "havárie": "single_vehicle_crash", "jiný druh nehody": "other"},
    "main_cause": {
        "nesprávný způsob jízdy": "improper_driving", "nedání přenosti v jízdě": "failure_to_yield",
        "nepřiměřená rychlost jízdy": "speeding", "nesprávé předjíždění": "improper_overtaking",
        "technická závada vozidla": "vehicle_defect", "nezaviněno řidičem": "not_driver_fault"},
    "weather": {
        "neztížené": "clear", "déšť": "rain", "na počátku deště, slabý déšť, mrholení apod.": "light_rain",
        "sněžení": "snow", "mlha": "fog", "tvoří se námraza, náledí": "icing",
        "nárazový vítr (boční, vichřice apod.)": "strong_wind", "jiné ztížené": "other_adverse"},
    "road_surface": {
        "povrch suchý, neznečistěný": "dry", "povrch mokrý": "wet",
        "povrch suchý, znečistěný (písek, prach, listí, štěrk atd.)": "dry_dirty",
        "na vozovce je náledí, ujetý sníh - neposypané": "ice_untreated",
        "na vozovce je náledí, ujetý sníh - posypané": "ice_treated",
        "souvislá sněhová vrstva, rozbředlý sníh": "snow_layer", "na vozovce je bláto": "mud",
        "na vozovce je rozlitý olej, nafta apod.": "oil_spill",
        "náhlá změna stavu vozovky (námraza na mostu, místní náledí)": "sudden_change",
        "jiný stav povrchu vozovky v době nehod": "other"},
    "road_type": {
        "komunikace místní": "local_road", "komunikace sledovaná (ve vybraných městech)": "monitored_road",
        "uzel (křižovatka sledovaná ve vybraných městech)": "monitored_junction",
        "komunikace účelová - ostatní (parkoviště, odpočívky apod.": "service_road_parking",
        "komunikace účelová - polní a lesní cesty atd.": "field_forest_road",
        "dálnice": "motorway", "silnice I. třídy": "class_I_road",
        "silnice II. třídy": "class_II_road", "silnice III. třídy": "class_III_road"},
    "visibility": {
        "ve dne, viditelnost nezhoršená vlivem povětrnostních podmínek": "day_good",
        "ve dne, zhoršená viditelnost (svítání, soumrak)": "day_dawn_dusk",
        "ve dne, zhoršená viditelnost vlivem povětrnostních podmínek (mlha, sněžení, déšť apod.)": "day_weather_reduced",
        "v noci - s veřejným osvětlením, viditelnost nezhoršená vlivem povětrnostních podmínek": "night_lit_good",
        "v noci - s veřejným osvětlením, zhoršená viditelnost vlivem povětrnostních podmínek (mlha, déšť, sněžení apod.)": "night_lit_weather_reduced",
        "v noci - bez veřejného osvětlení, viditelnost nezhoršená vlivem povětrnostních podmínek": "night_unlit_good",
        "v noci - bez veřejného osvětlení, viditelnost zhoršená vlivem povětrnostních podmínek (mlha, déšť, sněžení apod.": "night_unlit_weather_reduced"},
    "fault": {
        "řidičem motorového vozidla": "motor_vehicle_driver", "řidičem nemotorového vozidla": "non_motor_driver",
        "chodcem": "pedestrian", "lesní zvěří, domácím zvířectvem": "animal",
        "závadou komunikace": "road_defect", "technickou závadou vozidla": "vehicle_defect",
        "jiným účastníkem silničního provozu": "other_participant", "jiné zaviněn": "other"},
    "person_role": {
        "řidič": "driver",
        "spolucestující na předním sedadle vedle řidiče nebo spolujezdec (cestující) na motocyklu, jízdním kole": "front_passenger",
        "spolucestující na zadním sedadle": "rear_passenger",
        "ostatní spolucestující (i v postranním vozíku motocyklu)": "other_passenger"},
    "vehicle_type": {
        "osobní automobil bez přívěsu": "car", "osobní automobil s přívěsem": "car_with_trailer",
        "nezjištěno, řidič ujel": "unknown_driver_fled",
        "nákladní automobil (včetně multikáry, autojeřábu, cisterny atd.)": "truck",
        "nákladní automobil s návěsem": "truck_semitrailer", "nákladní automobil s přívěsem": "truck_with_trailer",
        "chodec": "pedestrian", "jízdní kolo": "bicycle", "autobus": "bus", "trolejbus": "trolleybus",
        "tramvaj": "tram", "vlak": "train",
        "motocykl (včetně sidecarů, skútrů apod.)": "motorcycle", "malý motocykl (do 50 ccm)": "small_motorcycle",
        "moped": "moped", "koloběžka": "scooter", "traktor (i s přívěsem)": "tractor",
        "jiné motorové vozidlo (zemědělské, lesní, stavební stroje atd.)": "other_motor",
        "jiné nemotorové vozidlo": "other_non_motor", "jiný druh vozidl": "other", "povoz, jízda na koni": "horse"},
    "driver_condition": {
        "dobrý -žádné nepříznivé okolnosti nebyly zjiště": "good",
        "pod vlivem alkoholu obsah alkoholu v krvi 1 ‰ a víc": "alcohol_over_1",
        "pod vlivem alkoholu, obsah alkoholu v krvi do 0,99 ‰": "alcohol_under_1",
        "unaven, usnul, náhlá fyzická indispozic": "tired_or_indisposed",
        "pod vlivem léků, narkoti": "drugs_or_medication", "jiný nepříznivý sta": "other_adverse",
        "nemoc, úraz apod.": "illness", "invalid": "disabled",
        "řidič při jízdě zemřel (infarkt apod.": "died_while_driving", "pokus o sebevraždu, sebevražd": "suicide_attempt"},
    "person_injury": {"bez zraněn": "none", "bez zranění": "none", "lehké zranění": "light",
                      "těžké zranění": "severe", "usmrcení": "killed"},
}


def translate(df):
    """Rename columns to English and map the most used category values."""
    df = df.rename(columns=COLUMNS)
    for col, mapping in VALUES.items():
        if col in df.columns:
            df[col] = df[col].map(mapping).fillna(df[col])
    return df
