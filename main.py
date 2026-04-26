from agent import extract_skills, assess_skill, generate_learning_plan,analyze_gap

jd = input("Enter Job Description:\n")
resume = input("Enter Resume:\n")


skills_data = extract_skills(jd, resume)

jd_skills = skills_data["jd_skills"]
resume_skills = skills_data["resume_skills"]

print("JD Skills:", jd_skills)
print("Resume Skills:", resume_skills)

common_skills = list(set(jd_skills) & set(resume_skills))
print("Common Skills:", common_skills)


for skill in common_skills[:2]:
    questions = assess_skill(skill)
    print(f"\nAssessment for {skill}:\n", questions)

analysis = analyze_gap(jd_skills, resume_skills)
print("\nSkill Gap Analysis:\n", analysis)

missing_skills = list(set(jd_skills) - set(resume_skills))
print("\nMissing Skills:", missing_skills)

if missing_skills:
    plan = generate_learning_plan(missing_skills)
    print("\nLearning Plan:\n", plan)
else:
    print("\n No major missing Skill gap.")

score = int((len(common_skills) / len(jd_skills)) * 100)
print(f"\nMatch Score: {score}%")