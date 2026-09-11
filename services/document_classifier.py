import re


CATEGORIES = [
    "Admission",
    "Academic",
    "Examination",
    "Attendance",
    "Hostel",
    "Fees",
    "Scholarships",
    "Notices",
    "Other"
]


CATEGORY_KEYWORDS = {
    "Admission": [
        "admission",
        "admissions",
        "eligibility",
        "applicant",
        "application",
        "enrollment"
    ],

    "Academic": [
        "academic",
        "curriculum",
        "syllabus",
        "course",
        "semester",
        "program",
        "programme",
        "credit"
    ],

    "Examination": [
        "examination",
        "exam",
        "assessment",
        "question paper",
        "evaluation",
        "result",
        "semester examination"
    ],

    "Attendance": [
        "attendance",
        "minimum attendance",
        "attendance requirement",
        "absent",
        "presence"
    ],

    "Hostel": [
        "hostel",
        "hostel room",
        "mess",
        "residence",
        "accommodation"
    ],

    "Fees": [
        "fee",
        "fees",
        "tuition",
        "payment",
        "charges",
        "refund",
        "financial"
    ],

    "Scholarships": [
        "scholarship",
        "scholarships",
        "financial aid",
        "fellowship",
        "merit scholarship"
    ],

    "Notices": [
        "notice",
        "notification",
        "circular",
        "announcement",
        "important notice"
    ]
}


def normalize_text(text):
    text = text.lower()

    text = re.sub(
        r"[^a-z0-9\s]",
        " ",
        text
    )

    text = re.sub(
        r"\s+",
        " ",
        text
    )

    return text.strip()


def classify_document(
    title,
    text
):
    title_text = normalize_text(title)
    document_text = normalize_text(text)

    scores = {
        category: 0
        for category in CATEGORIES
    }

    for category, keywords in CATEGORY_KEYWORDS.items():

        for keyword in keywords:

            keyword_text = normalize_text(
                keyword
            )

            if keyword_text in title_text:
                scores[category] += 5

            if keyword_text in document_text:
                scores[category] += 1

    best_category = max(
        scores,
        key=scores.get
    )

    if scores[best_category] == 0:
        return "Other"

    return best_category