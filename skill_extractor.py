SKILLS = [
    "python",
    "java",
    "javascript",
    "html",
    "html5",
    "css",
    "sql",
    "machine learning",
    "artificial intelligence",
    "data science",
    "nlp",
    "natural language processing",
    "computer vision",
    "react",
    "node.js",
    "flask",
    "django",
    "git",
    "github",
    "docker",
    "aws",
    "power bi",
    "tableau",
    "excel",
    "postman",
    "rest api"
]


def extract_skills(text):
    text = text.lower()

    found_skills = []

    for skill in SKILLS:
        if skill in text:
            found_skills.append(skill.title())

    return found_skills