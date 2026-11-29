import random
import os

first_names = [
    "James", "John", "Robert", "Michael", "William", "David", "Richard", "Joseph",
    "Thomas", "Charles", "Mary", "Patricia", "Jennifer", "Linda", "Elizabeth",
    "Barbara", "Susan", "Jessica", "Sarah", "Karen", "Lisa", "Nancy", "Betty",
    "Margaret", "Sandra", "Ashley", "Kimberly", "Emily", "Donna", "Michelle",
    "Dorothy", "Carol", "Amanda", "Melissa", "Deborah", "Stephanie", "Rebecca",
    "Laura", "Shirley", "Cynthia", "Kathleen", "Amy", "Anna", "Brenda", "Pamela",
    "Nicole", "Samantha", "Katherine", "Christine", "Debra", "Rachel", "Carolyn",
    "Janet", "Maria", "Heather", "Diane", "Virginia", "Helen", "Olivia", "Emily",
    "Ava", "Isabella", "Sophia", "Mia", "Charlotte", "Amelia", "Harper", "Evelyn",
    "Abigail", "Ella", "Lily", "Elizabeth", "Camila", "Sofia", "Avery", "Eleanor"
]

last_names = [
    "Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis",
    "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez", "Wilson", "Anderson",
    "Thomas", "Taylor", "Moore", "Jackson", "Martin", "Lee", "Perez", "Thompson",
    "White", "Harris", "Sanchez", "Clark", "Ramirez", "Lewis", "Robinson", "Walker",
    "Young", "Allen", "King", "Wright", "Scott", "Torres", "Nguyen", "Hill", "Flores",
    "Green", "Adams", "Nelson", "Baker", "Hall", "Rivera", "Campbell", "Mitchell",
    "Carter", "Roberts", "Gomez", "Phillips", "Evans", "Turner", "Diaz", "Parker",
    "Cruz", "Edwards", "Collins", "Reyes", "Stewart", "Morris", "Morales", "Murphy",
    "Cook", "Rogers", "Gutierrez", "Ortiz", "Morgan", "Cooper", "Peterson", "Bailey"
]

total_emails = 1000000
num_files = 6
emails_per_file = total_emails // num_files
remainder = total_emails % num_files

desktop_path = os.path.join(os.environ.get("USERPROFILE", "C:\\Users\\Public"), "Desktop")

print(f"جاري توليد {total_emails} إيميل مقسم لـ {num_files} ملفات...")

for i in range(num_files):
    # حساب عدد الإيميلات لهذا الملف (يتم إضافة الباقي للملف الأخير تلقائياً)
    current_count = emails_per_file
    if i == num_files - 1:
        current_count += remainder
    
    filename = f"emails_part_{i + 1}.txt"
    output_file = os.path.join(desktop_path, filename)
    
    print(f"جاري إنشاء الملف: {filename} ({current_count} إيميل)...")
    
    try:
        with open(output_file, "w", encoding="utf-8") as f:
            for _ in range(current_count):
                first = random.choice(first_names)
                last = random.choice(last_names)
                num = random.randint(10, 9999)
                separator = random.choice([".", "_", ""])
                email = f"{first}{separator}{last}{num}@gmail.com"
                f.write(email + "\n")
    except Exception as e:
        print(f"خطأ في إنشاء {filename}: {e}")

print("تم الانتهاء من جميع الملفات.")
