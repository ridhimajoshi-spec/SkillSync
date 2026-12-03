
import csv

# -------------------- FILE SETUP --------------------

DATA_FOLDER = "data"

FILES = {
    "students": "students.csv",
    "skills": "skills.csv",
    "projects": "projects.csv",
    "certifications": "certifications.csv",
    "career_roles": "career_roles.csv",
    "role_skills": "role_skills.csv"
}

HEADERS = {
    "students": ["student_id", "name"],
    "skills": ["student_id", "skill_name", "proficiency"],
    "projects": ["student_id", "project_name", "description"],
    "certifications": ["student_id", "certification_name", "organization"],
    "career_roles": ["role_id", "role_name"],
    "role_skills": ["role_id", "required_skill"]
}


def file_path(key):
    return "data/" + FILES[key]


def write_csv(key, records):
    with open(file_path(key), "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=HEADERS[key])
        writer.writeheader()
        writer.writerows(records)


def read_csv(key):
    with open(file_path(key), "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def setup_files():
    for key in FILES:
        try:
            read_csv(key)
        except FileNotFoundError:
            write_csv(key, [])

    if not read_csv("career_roles"):
        roles = [
            {"role_id": "R01", "role_name": "AI Engineer"},
            {"role_id": "R02", "role_name": "Web Developer"},
            {"role_id": "R03", "role_name": "Data Analyst"}
        ]

        role_skills_data = [
            {"role_id": "R01", "required_skill": "Python"},
            {"role_id": "R01", "required_skill": "SQL"},
            {"role_id": "R01", "required_skill": "Machine Learning"},
            {"role_id": "R01", "required_skill": "Mathematics"},

            {"role_id": "R02", "required_skill": "HTML"},
            {"role_id": "R02", "required_skill": "CSS"},
            {"role_id": "R02", "required_skill": "JavaScript"},
            {"role_id": "R02", "required_skill": "Python"},

            {"role_id": "R03", "required_skill": "Python"},
            {"role_id": "R03", "required_skill": "SQL"},
            {"role_id": "R03", "required_skill": "Statistics"},
            {"role_id": "R03", "required_skill": "Excel"}
        ]

        write_csv("career_roles", roles)
        write_csv("role_skills", role_skills_data)


# -------------------- CLASSES --------------------

class Person:
    def __init__(self, name):
        self.name = name

    def display_details(self):
        print("Name:", self.name)


class Student(Person):
    def __init__(self, student_id, name):
        super().__init__(name)
        self.student_id = student_id

    def display_details(self):
        print(f"Student ID: {self.student_id}, Name: {self.name}")


class Skill:
    def __init__(self, student_id, skill_name, proficiency):
        self.student_id = student_id
        self.skill_name = skill_name
        self.proficiency = proficiency


class Project:
    def __init__(self, student_id, project_name, description):
        self.student_id = student_id
        self.project_name = project_name
        self.description = description


class Certification:
    def __init__(self, student_id, certification_name, organization):
        self.student_id = student_id
        self.certification_name = certification_name
        self.organization = organization


class CareerRole:
    def __init__(self, role_id, role_name):
        self.role_id = role_id
        self.role_name = role_name


# -------------------- DATA STRUCTURES --------------------

students = []
skills = []
projects = []
certifications = []
career_roles = []
role_skills = []


# -------------------- SAVE AND LOAD DATA --------------------

def save_data():
    write_csv("students", [
        {"student_id": s.student_id, "name": s.name}
        for s in students
    ])

    write_csv("skills", [
        {
            "student_id": s.student_id,
            "skill_name": s.skill_name,
            "proficiency": s.proficiency
        }
        for s in skills
    ])

    write_csv("projects", [
        {
            "student_id": p.student_id,
            "project_name": p.project_name,
            "description": p.description
        }
        for p in projects
    ])

    write_csv("certifications", [
        {
            "student_id": c.student_id,
            "certification_name": c.certification_name,
            "organization": c.organization
        }
        for c in certifications
    ])


def load_data():
    global students, skills, projects, certifications
    global career_roles, role_skills

    students = [
        Student(row["student_id"], row["name"])
        for row in read_csv("students")
    ]

    skills = [
        Skill(row["student_id"], row["skill_name"], row["proficiency"])
        for row in read_csv("skills")
    ]

    projects = [
        Project(row["student_id"], row["project_name"], row["description"])
        for row in read_csv("projects")
    ]

    certifications = [
        Certification(
            row["student_id"],
            row["certification_name"],
            row["organization"]
        )
        for row in read_csv("certifications")
    ]

    career_roles = [
        CareerRole(row["role_id"], row["role_name"])
        for row in read_csv("career_roles")
    ]

    role_skills = read_csv("role_skills")


def find_student(student_id):
    for student in students:
        if student.student_id == student_id:
            return student
    return None


# -------------------- STUDENT MANAGEMENT --------------------

def add_student():
    student_id = input("Enter Student ID: ").strip()

    if find_student(student_id):
        print("Student ID already exists.")
        return

    name = input("Enter Student Name: ").strip()

    if not student_id or not name:
        print("Student ID and name cannot be empty.")
        return

    students.append(Student(student_id, name))
    save_data()
    print("Student added successfully!")


def view_students():
    if not students:
        print("No students found.")
    else:
        for student in students:
            student.display_details()

    input("\nPress Enter to return to the menu...")


def search_student():
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)

    if student:
        print("Student found!")
        student.display_details()
    else:
        print("Student not found.")


def update_student():
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)

    if student:
        new_name = input("Enter new name: ").strip()

        if new_name:
            student.name = new_name
            save_data()
            print("Student updated successfully!")
        else:
            print("Name cannot be empty.")
    else:
        print("Student not found.")


def delete_student():
    student_id = input("Enter Student ID: ").strip()
    student = find_student(student_id)

    if student:
        students.remove(student)

        global skills, projects, certifications

        skills = [s for s in skills if s.student_id != student_id]
        projects = [p for p in projects if p.student_id != student_id]
        certifications = [
            c for c in certifications if c.student_id != student_id
        ]

        save_data()
        print("Student deleted successfully!")
    else:
        print("Student not found.")


# -------------------- SKILL MANAGEMENT --------------------

def add_skill():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    skill_name = input("Enter Skill Name: ").strip()

    if not skill_name:
        print("Skill name cannot be empty.")
        return

    proficiency = input(
        "Enter Proficiency (Beginner/Intermediate/Advanced): "
    ).strip().capitalize()

    while proficiency not in ["Beginner", "Intermediate", "Advanced"]:
        print("Invalid proficiency level.")
        proficiency = input(
            "Enter Beginner, Intermediate or Advanced: "
        ).strip().capitalize()

    skills.append(Skill(student_id, skill_name, proficiency))
    save_data()
    print("Skill added successfully!")


def view_skills():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    found = False

    for skill in skills:
        if skill.student_id == student_id:
            found = True
            print(
                f"Skill: {skill.skill_name}, "
                f"Proficiency: {skill.proficiency}"
            )

    if not found:
        print("No skills found for this student.")


# -------------------- PROJECT MANAGEMENT --------------------

def add_project():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    project_name = input("Enter Project Name: ").strip()
    description = input("Enter Project Description: ").strip()

    if not project_name:
        print("Project name cannot be empty.")
        return

    projects.append(Project(student_id, project_name, description))
    save_data()
    print("Project added successfully!")


def view_projects():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    found = False

    for project in projects:
        if project.student_id == student_id:
            found = True
            print("Project:", project.project_name)
            print("Description:", project.description)

    if not found:
        print("No projects found.")


# -------------------- CERTIFICATION MANAGEMENT --------------------

def add_certification():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    name = input("Enter Certification Name: ").strip()
    organization = input("Enter Organization: ").strip()

    if not name:
        print("Certification name cannot be empty.")
        return

    certifications.append(
        Certification(student_id, name, organization)
    )

    save_data()
    print("Certification added successfully!")


def view_certifications():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    found = False

    for cert in certifications:
        if cert.student_id == student_id:
            found = True
            print("Certification:", cert.certification_name)
            print("Organization:", cert.organization)

    if not found:
        print("No certifications found.")


# -------------------- CAREER ANALYSIS --------------------

def compare_career_roles():
    student_id = input("Enter Student ID: ").strip()

    if not find_student(student_id):
        print("Student not found.")
        return

    student_skill_names = [
        s.skill_name.strip().lower()
        for s in skills
        if s.student_id == student_id
    ]

    if not student_skill_names:
        print("Add skills before performing career analysis.")
        return

    results = []

    for role in career_roles:
        required_skills = [
            row["required_skill"]
            for row in role_skills
            if row["role_id"] == role.role_id
        ]

        if not required_skills:
            continue

        matched = [
            skill for skill in required_skills
            if skill.lower() in student_skill_names
        ]

        missing = [
            skill for skill in required_skills
            if skill.lower() not in student_skill_names
        ]

        score = (len(matched) / len(required_skills)) * 100

        results.append({
            "role": role.role_name,
            "score": score,
            "matched": matched,
            "missing": missing
        })

    results.sort(key=lambda item: item["score"], reverse=True)

    print("\n------ CAREER MATCH REPORT ------")

    for result in results:
        print("\nCareer Role:", result["role"])
        print(f"Match Percentage: {result['score']:.2f}%")
        print("Matching Skills:", ", ".join(result["matched"]))
        print("Skills to Learn:", ", ".join(result["missing"]) or "None")

    if results:
        print("\nBest Matching Role:", results[0]["role"])


# -------------------- MAIN MENU --------------------

def main_menu():
    while True:
        print("\n========== SKILLSYNC ==========")
        print("1. Add Student")
        print("2. View Students")
        print("3. Search Student")
        print("4. Update Student")
        print("5. Delete Student")
        print("6. Add Skill")
        print("7. View Skills")
        print("8. Add Project")
        print("9. View Projects")
        print("10. Add Certification")
        print("11. View Certifications")
        print("12. Compare Career Roles")
        print("0. Exit")

        choice = input("\nEnter your choice: ").strip()

        if choice == "1":
            add_student()
        elif choice == "2":
            view_students()
        elif choice == "3":
            search_student()
        elif choice == "4":
            update_student()
        elif choice == "5":
            delete_student()
        elif choice == "6":
            add_skill()
        elif choice == "7":
            view_skills()
        elif choice == "8":
            add_project()
        elif choice == "9":
            view_projects()
        elif choice == "10":
            add_certification()
        elif choice == "11":
            view_certifications()
        elif choice == "12":
            compare_career_roles()
        elif choice == "0":
            print("Thank you for using SkillSync!")
            break
        else:
            print("Invalid choice. Please try again.")


# -------------------- PROGRAM EXECUTION --------------------

if __name__ == "__main__":
    setup_files()
    load_data()
    main_menu()
