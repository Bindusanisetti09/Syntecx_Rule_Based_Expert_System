from inference_engine import ExpertSystem
engine = ExpertSystem()
engine.add_rule(["runny_nose"], "DISEASE:Common Cold")
engine.add_rule(["sneezing"], "DISEASE:Common Cold")
engine.add_rule(["sore_throat"], "DISEASE:Common Cold")
engine.add_rule(["cough"], "DISEASE:Common Cold")

engine.add_rule(["fever"], "DISEASE:Influenza")
engine.add_rule(["dry_cough"], "DISEASE:Influenza")
engine.add_rule(["body_pain"], "DISEASE:Influenza")
engine.add_rule(["fatigue"], "DISEASE:Influenza")

engine.add_rule(["fever"], "DISEASE:COVID-19")
engine.add_rule(["dry_cough"], "DISEASE:COVID-19")
engine.add_rule(["loss_of_taste"], "DISEASE:COVID-19")
engine.add_rule(["loss_of_smell"], "DISEASE:COVID-19")

engine.add_rule(["high_fever"], "DISEASE:Dengue")
engine.add_rule(["rash"], "DISEASE:Dengue")
engine.add_rule(["joint_pain"], "DISEASE:Dengue")
engine.add_rule(["headache"], "DISEASE:Dengue")

engine.add_rule(["high_fever"], "DISEASE:Malaria")
engine.add_rule(["night_sweats"], "DISEASE:Malaria")
engine.add_rule(["vomiting"], "DISEASE:Malaria")
engine.add_rule(["headache"], "DISEASE:Malaria")

# COVID-19 (2-symptom rules)

engine.add_rule(
    ["fever", "dry_cough"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["fever", "loss_of_taste"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["fever", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["dry_cough", "loss_of_taste"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["dry_cough", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

# Dengue (2-symptom rules)

engine.add_rule(["high_fever", "rash"], "DISEASE:Dengue")
engine.add_rule(["high_fever", "joint_pain"], "DISEASE:Dengue")
engine.add_rule(["high_fever", "headache"], "DISEASE:Dengue")
engine.add_rule(["rash", "joint_pain"], "DISEASE:Dengue")
engine.add_rule(["rash", "headache"], "DISEASE:Dengue")
engine.add_rule(["joint_pain", "headache"], "DISEASE:Dengue")

# COVID-19 (3-symptom rules)

engine.add_rule(
    ["fever", "dry_cough", "loss_of_taste"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["fever", "dry_cough", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["fever", "loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["dry_cough", "loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

# Dengue (3-symptom rules)

engine.add_rule(
    ["high_fever", "rash", "joint_pain"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["high_fever", "rash", "headache"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["high_fever", "joint_pain", "headache"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["rash", "joint_pain", "headache"],
    "DISEASE:Dengue"
)

# COVID-19 (4-symptom rule)

engine.add_rule(
    ["fever", "dry_cough", "loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

# Dengue (4-symptom rule)

engine.add_rule(
    ["high_fever", "rash", "joint_pain", "headache"],
    "DISEASE:Dengue"
)

# Malaria (4-symptom rule)

engine.add_rule(
    ["high_fever", "night_sweats", "vomiting", "headache"],
    "DISEASE:Malaria"
)

engine.add_rule(
    ["symptom1", "symptom2", "symptom3", "symptom4"],
    "DISEASE:Disease Name"
)

engine.add_rule(["symptom1", "symptom2"], "DISEASE:Disease Name")
engine.add_rule(["symptom1", "symptom3"], "DISEASE:Disease Name")
engine.add_rule(["symptom1", "symptom4"], "DISEASE:Disease Name")
engine.add_rule(["symptom2", "symptom3"], "DISEASE:Disease Name")
engine.add_rule(["symptom2", "symptom4"], "DISEASE:Disease Name")
engine.add_rule(["symptom3", "symptom4"], "DISEASE:Disease Name")

engine.add_rule(["fever", "dry_cough"], "DISEASE:COVID-19")
engine.add_rule(["fever", "loss_of_taste"], "DISEASE:COVID-19")
engine.add_rule(["fever", "loss_of_smell"], "DISEASE:COVID-19")
engine.add_rule(["dry_cough", "loss_of_taste"], "DISEASE:COVID-19")
engine.add_rule(["dry_cough", "loss_of_smell"], "DISEASE:COVID-19")
engine.add_rule(["loss_of_taste", "loss_of_smell"], "DISEASE:COVID-19")

engine.add_rule(
    ["symptom1", "symptom2", "symptom3"],
    "DISEASE:Disease Name"
)

engine.add_rule(
    ["symptom1", "symptom2", "symptom4"],
    "DISEASE:Disease Name"
)

engine.add_rule(
    ["symptom1", "symptom3", "symptom4"],
    "DISEASE:Disease Name"
)

engine.add_rule(
    ["symptom2", "symptom3", "symptom4"],
    "DISEASE:Disease Name"
)

engine.add_rule(
    ["fever", "dry_cough", "loss_of_taste"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["fever", "dry_cough", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["fever", "loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["dry_cough", "loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["high_fever", "rash", "joint_pain"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["high_fever", "rash", "headache"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["high_fever", "joint_pain", "headache"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["rash", "joint_pain", "headache"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["symptom1", "symptom2", "symptom3", "symptom4"],
    "DISEASE:Disease Name"
)

engine.add_rule(
    ["fever", "dry_cough", "loss_of_taste", "loss_of_smell"],
    "DISEASE:COVID-19"
)

engine.add_rule(
    ["high_fever", "rash", "joint_pain", "headache"],
    "DISEASE:Dengue"
)

engine.add_rule(
    ["high_fever", "night_sweats", "vomiting", "headache"],
    "DISEASE:Malaria"
)

engine.add_rule(
    ["fever", "dry_cough", "body_pain", "fatigue"],
    "DISEASE:Influenza"
)

engine.add_rule(
    ["fever", "wet_cough", "chest_pain", "shortness_of_breath"],
    "DISEASE:Pneumonia"
)