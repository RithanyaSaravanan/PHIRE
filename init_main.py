import sqlite3
import os

DB_PATH = r"C:\My projects\PHire\main.db"

def init_main_db():
    if os.path.exists(DB_PATH):
        os.remove(DB_PATH)  # Start fresh each time
        print("Old main.db deleted")

    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()

    # Create candidates table
    cursor.execute('''
        CREATE TABLE candidates (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT UNIQUE NOT NULL,
            gender TEXT NOT NULL,
            dob TEXT NOT NULL,
            age INTEGER NOT NULL,
            experience_years INTEGER NOT NULL,
            skills TEXT NOT NULL,
            job_type TEXT NOT NULL,
            location TEXT NOT NULL
        )
    ''')

    # Create jobs table
    cursor.execute('''
        CREATE TABLE jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            company TEXT NOT NULL,
            location TEXT NOT NULL,
            job_type TEXT NOT NULL,
            required_skills TEXT NOT NULL,
            experience_required INTEGER NOT NULL
        )
    ''')

    # Create applications table
    cursor.execute('''
        CREATE TABLE applications (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            candidate_id INTEGER NOT NULL,
            job_id INTEGER NOT NULL,
            application_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status TEXT DEFAULT 'Applied',
            FOREIGN KEY (candidate_id) REFERENCES candidates(id),
            FOREIGN KEY (job_id) REFERENCES jobs(id)
        )
    ''')

    # Insert 15 sample jobs
    sample_jobs = [
        ("Software Engineer", "TechCorp", "Bangalore", "Full-time", "Python, SQL, Flask", 2),
        ("Data Analyst", "DataWorks", "Hyderabad", "Full-time", "Python, Excel, SQL", 1),
        ("Frontend Developer", "Webify", "Chennai", "Internship", "HTML, CSS, JavaScript, React", 0),
        ("Backend Developer", "CloudNet", "Pune", "Full-time", "Python, Django, SQL", 3),
        ("AI Engineer", "NeuroTech", "Remote", "Full-time", "Python, TensorFlow, PyTorch, ML", 2),
        ("Mobile App Developer", "Appify", "Bangalore", "Full-time", "Flutter, Dart, Firebase", 1),
        ("System Administrator", "InfraTech", "Hyderabad", "Full-time", "Linux, Networking, AWS", 2),
        ("UI/UX Designer", "CreativeWorks", "Chennai", "Full-time", "Figma, Photoshop, Illustrator", 1),
        ("DevOps Engineer", "CloudOps", "Pune", "Full-time", "Docker, Kubernetes, Jenkins, AWS", 3),
        ("Business Analyst", "BizLogic", "Bangalore", "Full-time", "Excel, SQL, Communication", 1),
        ("Machine Learning Engineer", "AI Labs", "Hyderabad", "Full-time", "Python, ML, Scikit-learn, TensorFlow", 2),
        ("Cybersecurity Specialist", "SecureNet", "Chennai", "Full-time", "Firewalls, Penetration Testing, Python", 3),
        ("Game Developer", "PlayWorks", "Remote", "Internship", "Unity, C#, Blender", 0),
        ("Cloud Architect", "SkyTech", "Bangalore", "Full-time", "AWS, Azure, GCP, Terraform", 4),
        ("Technical Support Engineer", "HelpDeskPro", "Hyderabad", "Full-time", "Troubleshooting, Windows, Linux", 1)
    ]
    cursor.executemany('''
        INSERT INTO jobs (title, company, location, job_type, required_skills, experience_required)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', sample_jobs)

    # Insert 15 sample candidates
    sample_candidates = [
        ("Alice Johnson","alice.johnson@example.com","Female","1995-04-12",28,3,"Python,Data Analysis,SQL","Full-time","Bangalore"),
        ("Bob Smith","bob.smith@example.com","Male","1992-09-10",31,6,"Java,Spring,Hibernate","Full-time","Pune"),
        ("Carol Lee","carol.lee@example.com","Female","1998-01-20",26,1,"HTML,CSS,JavaScript,React","Internship","Chennai"),
        ("David Kim","david.kim@example.com","Male","1990-07-05",33,8,"Python,Machine Learning,TensorFlow","Full-time","Remote"),
        ("Emma Davis","emma.davis@example.com","Female","1996-11-18",27,2,"Flutter,Dart,Mobile App Development","Full-time","Bangalore"),
        ("Frank Wilson","frank.wilson@example.com","Male","1993-06-30",30,5,"Linux,Networking,System Admin","Full-time","Hyderabad"),
        ("Grace Taylor","grace.taylor@example.com","Female","1997-03-15",27,3,"Figma,Sketch,Adobe XD","Full-time","Chennai"),
        ("Henry Brown","henry.brown@example.com","Male","1991-08-22",32,7,"AWS,Docker,Kubernetes","Full-time","Pune"),
        ("Isabella Martinez","isabella.m@example.com","Female","1995-05-28",28,4,"SQL,Excel,Data Analysis","Full-time","Bangalore"),
        ("Jack Thompson","jack.thompson@example.com","Male","1994-12-12",29,3,"Python,Machine Learning,Data Science","Full-time","Hyderabad"),
        ("Karen White","karen.white@example.com","Female","1999-02-07",25,1,"Unity,C#,Game Development","Internship","Remote"),
        ("Liam Scott","liam.scott@example.com","Male","1990-10-03",33,10,"Cloud Architecture,AWS,Azure","Full-time","Bangalore"),
        ("Mia Patel","mia.patel@example.com","Female","1996-07-14",27,3,"Python,SQL,Machine Learning","Full-time","Hyderabad"),
        ("Noah Johnson","noah.johnson@example.com","Male","1998-09-25",26,2,"Python,Django,REST API","Full-time","Chennai"),
        ("Olivia Williams","olivia.w@example.com","Female","1997-11-11",27,3,"Cybersecurity,Network Security","Full-time","Chennai")
    ]
    
    cursor.executemany('''
        INSERT INTO candidates (name,email,gender,dob,age,experience_years,skills,job_type,location)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', sample_candidates)

    conn.commit()
    conn.close()
    print("main.db created successfully with 15 jobs, 15 candidates & applications table!")

if __name__ == "__main__":
    init_main_db()