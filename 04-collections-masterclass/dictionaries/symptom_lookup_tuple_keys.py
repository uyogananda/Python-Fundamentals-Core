knowledge = {
    ("fever", "cough"): "Possible Flu",
    ("fever", "rash"): "Possible Measles",
    ("headache", "light sensitivity"): "Possible Migraine"
}

symptoms = ("fever", "cough")

print(knowledge.get(symptoms, "Unknown"))