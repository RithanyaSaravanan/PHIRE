from flask import Flask, request, jsonify, render_template, redirect, url_for
import psycopg2
from psycopg2.extras import RealDictCursor
from datetime import datetime
import os

app = Flask(__name__)

# ---------------------------
# PostgreSQL Database Setup
# ---------------------------
# Update these with your PostgreSQL credentials
DB_CONFIG = {
    'host': 'localhost',
    'database': 'phire_db',
    'user': 'phire_user',          # Use the new user
    'password': 'phire123',        # Use the simple password you set
    'port': '5432'
}

def get_db_connection():
    conn = psycopg2.connect(**DB_CONFIG)
    return conn

def get_db_cursor():
    conn = get_db_connection()
    return conn, conn.cursor(cursor_factory=RealDictCursor)

# ---------------------------
# Initialize PostgreSQL Database (Run once)
# ---------------------------
def init_postgresql_db():
    try:
        conn = get_db_connection()
        cursor = conn.cursor()
        
        # Create candidates table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS candidates (
                id SERIAL PRIMARY KEY,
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
            CREATE TABLE IF NOT EXISTS jobs (
                id SERIAL PRIMARY KEY,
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
            CREATE TABLE IF NOT EXISTS applications (
                id SERIAL PRIMARY KEY,
                candidate_id INTEGER NOT NULL,
                job_id INTEGER NOT NULL,
                application_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                status TEXT DEFAULT 'Applied',
                FOREIGN KEY (candidate_id) REFERENCES candidates(id),
                FOREIGN KEY (job_id) REFERENCES jobs(id)
            )
        ''')
        
        # Check if sample data already exists
        cursor.execute('SELECT COUNT(*) FROM jobs')
        job_count = cursor.fetchone()[0]
        
        if job_count == 0:
            # Insert sample jobs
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
            
            for job in sample_jobs:
                cursor.execute('''
                    INSERT INTO jobs (title, company, location, job_type, required_skills, experience_required)
                    VALUES (%s, %s, %s, %s, %s, %s)
                ''', job)
            
            # Insert sample candidates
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
            
            for candidate in sample_candidates:
                cursor.execute('''
                    INSERT INTO candidates (name, email, gender, dob, age, experience_years, skills, job_type, location)
                    VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
                ''', candidate)
        
        conn.commit()
        cursor.close()
        conn.close()
        print("PostgreSQL database initialized successfully!")
        
    except Exception as e:
        print(f"Error initializing PostgreSQL: {e}")

# ---------------------------
# Routes to serve HTML pages
# ---------------------------

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html')

@app.route('/candidate')
def candidate_page():
    return render_template('candidate.html')

@app.route('/update_candidate')
def update_candidate_page():
    return render_template('update_candidate.html')

@app.route('/open_roles_page')
def open_roles_page():
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('SELECT * FROM jobs')
        jobs = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('open_roles.html', jobs=jobs)
    except Exception as e:
        return f"Error loading jobs: {e}"

@app.route('/matching_candidates/<int:job_id>')
def matching_candidates_page(job_id):
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('SELECT * FROM jobs WHERE id = %s', (job_id,))
        job = cursor.fetchone()
        if not job:
            cursor.close()
            conn.close()
            return "Job not found"
        
        required_skills = [s.strip().lower() for s in job['required_skills'].split(',')]
        experience_required = job['experience_required']

        cursor.execute('SELECT * FROM candidates')
        candidates = cursor.fetchall()
        matched_candidates = []
        
        for candidate in candidates:
            candidate_skills = [s.strip().lower() for s in candidate['skills'].split(',')]
            if candidate['experience_years'] >= experience_required:
                common_skills = set(required_skills) & set(candidate_skills)
                if common_skills:
                    matched_candidates.append(candidate)
        
        cursor.close()
        conn.close()
        return render_template('matching_candidates.html', job=job, candidates=matched_candidates)
    except Exception as e:
        return f"Error fetching matching candidates: {e}"

@app.route('/my_applications')
def my_applications_page():
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('SELECT * FROM candidates')
        candidates = cursor.fetchall()
        cursor.close()
        conn.close()
        return render_template('my_applications.html', candidates=candidates)
    except Exception as e:
        return f"Error loading candidates: {e}"

# ---------------------------
# API Routes
# ---------------------------

@app.route('/add_candidate', methods=['POST'])
def add_candidate():
    data = request.json
    required_fields = ['name', 'email', 'gender', 'dob', 'age', 'experience_years', 'skills', 'job_type', 'location']
    for field in required_fields:
        if field not in data:
            return jsonify({"status": "error", "error": f"Missing required field: {field}"})
    
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('''
            INSERT INTO candidates (name, email, gender, dob, age, experience_years, skills, job_type, location)
            VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s)
        ''', (
            data['name'], data['email'], data['gender'], data['dob'], int(data['age']),
            int(data['experience_years']), data['skills'], data['job_type'], data['location']
        ))
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "success", "message": "Profile successfully saved!"})
    except psycopg2.IntegrityError:
        return jsonify({"status": "error", "error": "Email already exists. Please update your profile."})
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

@app.route('/get_candidate_by_email/<email>')
def get_candidate_by_email(email):
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('SELECT * FROM candidates WHERE email = %s', (email,))
        candidate = cursor.fetchone()
        cursor.close()
        conn.close()
        if candidate:
            return jsonify({"status": "success", "candidate": candidate})
        else:
            return jsonify({"status": "error", "error": "Candidate not found with this email address."})
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

@app.route('/update_candidate', methods=['PUT'])
def update_candidate():
    data = request.json
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('''
            UPDATE candidates SET name=%s, gender=%s, dob=%s, age=%s, experience_years=%s, skills=%s, job_type=%s, location=%s
            WHERE email=%s
        ''', (
            data['name'], data['gender'], data['dob'], int(data['age']), int(data['experience_years']),
            data['skills'], data['job_type'], data['location'], data['email']
        ))
        if cursor.rowcount == 0:
            return jsonify({"status": "error", "error": "Candidate not found with this email address."})
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "success", "message": "Profile successfully updated!"})
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

@app.route('/all_candidates')
def all_candidates():
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('SELECT * FROM candidates')
        candidates = cursor.fetchall()
        cursor.close()
        conn.close()
        return jsonify({"status": "success", "candidates": candidates})
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

# Get Matched Jobs for a Candidate
@app.route('/get_matched_jobs/<int:candidate_id>')
def get_matched_jobs(candidate_id):
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('SELECT * FROM candidates WHERE id = %s', (candidate_id,))
        candidate = cursor.fetchone()
        if not candidate:
            return jsonify({"status": "error", "error": "Candidate not found"})
        
        candidate_skills = []
        if candidate['skills']:
            skills_list = candidate['skills'].split(',')
            for skill in skills_list:
                cleaned_skill = skill.strip().lower()
                if cleaned_skill:
                    candidate_skills.append(cleaned_skill)
        
        cursor.execute('SELECT * FROM jobs')
        jobs = cursor.fetchall()
        
        cursor.execute('SELECT job_id FROM applications WHERE candidate_id = %s', (candidate_id,))
        applied_jobs = cursor.fetchall()
        applied_job_ids = [applied['job_id'] for applied in applied_jobs]
        
        matched_jobs = []
        
        for job in jobs:
            job_text = (
                (job.get('title', '') or '') + " " + 
                (job.get('required_skills', '') or '')
            ).lower()
            
            matching_skills = []
            for skill in candidate_skills:
                if skill and skill in job_text:
                    matching_skills.append(skill)
            
            if matching_skills:
                is_applied = job['id'] in applied_job_ids
                
                matched_jobs.append({
                    "id": job['id'],
                    "title": job['title'],
                    "employer_name": job.get('company', 'Tech Company'),
                    "status": "Open",
                    "date_posted": datetime.now().strftime("%Y-%m-%d"),
                    "location": job.get('location', 'Not specified'),
                    "job_type": job.get('job_type', 'Full-time'),
                    "required_skills": job.get('required_skills', ''),
                    "matching_skills": matching_skills,
                    "is_applied": is_applied
                })
        
        cursor.close()
        conn.close()
        return jsonify({"status": "success", "jobs": matched_jobs})
        
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

# Apply for Job
@app.route('/apply_for_job', methods=['POST'])
def apply_for_job():
    try:
        data = request.json
        candidate_id = data.get('candidate_id')
        job_id = data.get('job_id')
        
        conn, cursor = get_db_cursor()
        
        cursor.execute('SELECT * FROM applications WHERE candidate_id = %s AND job_id = %s', (candidate_id, job_id))
        existing_application = cursor.fetchone()
        
        if existing_application:
            return jsonify({"status": "error", "error": "Already applied for this job"})
        
        cursor.execute('''
            INSERT INTO applications (candidate_id, job_id, application_date, status) 
            VALUES (%s, %s, %s, %s)
        ''', (candidate_id, job_id, datetime.now().date(), 'Applied'))
        
        conn.commit()
        cursor.close()
        conn.close()
        return jsonify({"status": "success", "message": "Application submitted successfully"})
        
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

# Get application status for a candidate
@app.route('/get_application_status/<int:candidate_id>')
def get_application_status(candidate_id):
    try:
        conn, cursor = get_db_cursor()
        cursor.execute('''
            SELECT a.*, j.title as job_title, j.company 
            FROM applications a 
            JOIN jobs j ON a.job_id = j.id 
            WHERE a.candidate_id = %s
        ''', (candidate_id,))
        applications = cursor.fetchall()
        
        cursor.close()
        conn.close()
        return jsonify({
            "status": "success", 
            "applications": applications
        })
    except Exception as e:
        return jsonify({"status": "error", "error": str(e)})

if __name__ == '__main__':
    # Initialize PostgreSQL database on startup
    init_postgresql_db()
    app.run(debug=True, port=5000)