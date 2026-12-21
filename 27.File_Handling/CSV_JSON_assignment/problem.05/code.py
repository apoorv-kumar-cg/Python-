import json

profile = {"name": "Ravi", "skills": ["Python", "Git"], "active": True}

with open("Python-/27.File_Handling/CSV_JSON_assignment/problem.05/profile.json", mode="w", encoding="utf-8") as file:
    json.dump(profile, file, indent=4)