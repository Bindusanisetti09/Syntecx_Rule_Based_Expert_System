from rules import engine

print("="*60)
print("RULE BASED EXPERT SYSTEM")
print("="*60)

print("\nEnter symptoms separated by commas.\n")

symptoms = input("Symptoms : ").lower().split(",")

for symptom in symptoms:
    symptom = symptom.strip()

    if symptom != "":
        engine.add_fact(symptom)

engine.forward_chain()

print("\n========== Possible Diseases ==========\n")

diseases = engine.get_results()

if len(diseases) == 0:
    print("No disease matched.")

else:

    for disease in diseases:
        print("•", disease)

engine.print_reasoning()