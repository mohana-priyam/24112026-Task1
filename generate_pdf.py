
import pymupdf
import os

os.makedirs("input", exist_ok=True)

doc = pymupdf.open()

policies = [
    ("Company HR Policy", "This document explains company human resource policies."),
    ("Introduction", "The HR department manages recruitment, onboarding and employee records."),
    ("Leave Policy", "Employees can apply for annual leave, sick leave and casual leave."),
    ("Attendance", "Employees must report to work on time. Attendance is recorded daily."),
    ("Work From Home", "Employees can work remotely with manager approval."),
    ("Employee Benefits", "Benefits include insurance, paid leave and training."),
    ("Salary Policy", "Salaries are processed monthly and credited to employee bank accounts."),
    ("Code of Conduct", "Employees must maintain honesty and professionalism."),
    ("Holiday Policy", "The company publishes an annual holiday calendar."),
    ("Performance Management", "Employee performance is evaluated periodically."),
    ("Data Security", "Employees must protect confidential company information."),
    ("Conclusion", "All employees must follow company HR policies.")
]

for heading, content in policies:
    page = doc.new_page()

    page.insert_text(
        (60, 80),
        heading,
        fontsize=22,
        fontname="helv"
    )

    page.insert_textbox(
        pymupdf.Rect(60, 120, 530, 400),
        content + "\n\nEmployee Responsibilities:\n"
        "1. Follow company guidelines.\n"
        "2. Maintain professional communication.\n"
        "3. Complete assigned tasks.\n"
        "4. Contact HR for support.",
        fontsize=12,
        fontname="helv"
    )

doc.save("input/policy.pdf")
doc.close()

print("Sample HR Policy PDF created successfully!")
print("Total Pages: 12") 