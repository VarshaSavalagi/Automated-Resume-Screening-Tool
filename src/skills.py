def load_required_skills():

    skills = []

    with open("data/required_skills.txt", "r") as file:

        for line in file:
            skills.append(line.strip().lower())

    return skills


def extract_skills(text, required_skills):

    found_skills = []

    for skill in required_skills:

        if skill in text:
            found_skills.append(skill)

    return found_skills