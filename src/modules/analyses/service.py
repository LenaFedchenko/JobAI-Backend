from difflib import SequenceMatcher
from src.modules.resumes.models import Resume
from src.modules.vacancies.models import Vacancy


def analyze_resume_and_vacancy(
    resume: Resume,
    vacancy: Vacancy,
) -> dict:
    resume_skills = f"{resume.skills}".lower()
    resume_text = f"{resume.text}".lower()
    vacancy_requirements = f"{vacancy.requirements}".lower()
    vacancy_description = f"{vacancy.description}".lower()

    matcher_skills = SequenceMatcher(None, resume_skills, vacancy_requirements)
    percentage_skills = matcher_skills.ratio() * 100

    matcher_descriptions = SequenceMatcher(None, resume_text, vacancy_description)
    percentage_descriptions = matcher_descriptions.ratio() * 100

    match_score = (percentage_skills + percentage_descriptions) // 2

    list_for_improving = []
    for skill in vacancy_requirements.split(","):
        if skill not in resume_skills.split(","):
            list_for_improving.append(skill)
    recommendations = f"Навички, які є обовʼязковими: {str(list_for_improving)}"
    cover_letter = (
        f"Добрий день!\n\n"
        f"Мене зацікавила вакансія «{vacancy.title}» "
        f"у компанії «{vacancy.company}». "
        f"Мої навички та досвід частково відповідають "
        f"вимогам цієї позиції. "
        f"Буду радий детальніше обговорити мою кандидатуру."
    )
    return {
        "match_score": int(match_score),
        "recommendations": recommendations,
        "missing_skills": ", ".join(list_for_improving),
        "cover_letter": cover_letter,
    }