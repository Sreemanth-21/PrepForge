import json
import os
import random

COMPANIES = [
    {
        "company": "Google",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round 1", "DSA Round 2", "Googleyness HR"],
        "tech_stack": ["Python", "C++", "Distributed Systems", "Kubernetes"],
        "culture_notes": "Heavy emphasis on algorithms and data structures.",
        "difficulty_level": "Hard",
        "tips": ["Always state time and space complexity"],
        "common_mistakes": ["Jumping into code without a plan"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "hard"},
            {"topic": "Trees", "frequency": "high", "difficulty": "medium"},
            {"topic": "Graphs", "frequency": "high", "difficulty": "hard"},
            {"topic": "Dynamic Programming", "frequency": "high", "difficulty": "hard"},
            {"topic": "System Design", "frequency": "medium", "difficulty": "hard"},
            {"topic": "Behavioral", "frequency": "medium", "difficulty": "easy"}
        ]
    },
    {
        "company": "Amazon",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round", "LP Round", "Bar Raiser"],
        "tech_stack": ["Java", "AWS", "DynamoDB", "Lambda"],
        "culture_notes": "Leadership Principles (LPs) are crucial.",
        "difficulty_level": "Medium",
        "tips": ["Use STAR method for LP questions"],
        "common_mistakes": ["Ignoring the Leadership Principles"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "Strings", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Dynamic Programming", "frequency": "medium", "difficulty": "hard"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "medium"},
            {"topic": "System Design", "frequency": "low", "difficulty": "medium"}
        ]
    },
    {
        "company": "Microsoft",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "Technical Round 1", "Technical Round 2", "HR"],
        "tech_stack": ["C#", ".NET", "Azure", "SQL Server"],
        "culture_notes": "Values strong fundamentals and OS concepts.",
        "difficulty_level": "Medium",
        "tips": ["Brush up on Object Oriented Programming"],
        "common_mistakes": ["Not knowing basic C# concepts if listed on resume"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "high", "difficulty": "medium"},
            {"topic": "Graphs", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Dynamic Programming", "frequency": "medium", "difficulty": "hard"},
            {"topic": "OS", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Behavioral", "frequency": "medium", "difficulty": "easy"}
        ]
    },
    {
        "company": "Microsoft",
        "role": "Data Analyst Intern",
        "interview_rounds": ["OA", "SQL Round", "Case Study", "HR"],
        "tech_stack": ["Python", "SQL", "Excel", "Power BI", "Azure"],
        "culture_notes": "Analytical thinking and clear communication.",
        "difficulty_level": "Medium",
        "tips": ["Practice complex SQL joins"],
        "common_mistakes": ["Messing up GROUP BY clauses"],
        "topics": [
            {"topic": "SQL", "frequency": "high", "difficulty": "medium"},
            {"topic": "Python", "frequency": "high", "difficulty": "medium"},
            {"topic": "Statistics", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Excel", "frequency": "medium", "difficulty": "easy"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "easy"},
            {"topic": "Case Study", "frequency": "medium", "difficulty": "hard"}
        ]
    },
    {
        "company": "Infosys",
        "role": "SDE Fresher",
        "interview_rounds": ["Online Test", "Technical Interview", "HR Interview"],
        "tech_stack": ["Java", "Python", "SQL", "Spring Boot"],
        "culture_notes": "Service-based company, focuses on trainability.",
        "difficulty_level": "Easy",
        "tips": ["Know your resume well"],
        "common_mistakes": ["Failing basic aptitude questions"],
        "topics": [
            {"topic": "Arrays", "frequency": "medium", "difficulty": "easy"},
            {"topic": "Strings", "frequency": "high", "difficulty": "easy"},
            {"topic": "OOP", "frequency": "high", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "high", "difficulty": "medium"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "easy"},
            {"topic": "OS", "frequency": "medium", "difficulty": "easy"}
        ]
    },
    {
        "company": "TCS",
        "role": "SDE Fresher",
        "interview_rounds": ["TCS NQT", "Technical Interview", "MR", "HR"],
        "tech_stack": ["Java", "C", "SQL", "Python"],
        "culture_notes": "Mass recruiter, straightforward process.",
        "difficulty_level": "Easy",
        "tips": ["Practice aptitude strongly"],
        "common_mistakes": ["Getting stuck on puzzles"],
        "topics": [
            {"topic": "Arrays", "frequency": "medium", "difficulty": "easy"},
            {"topic": "Strings", "frequency": "medium", "difficulty": "easy"},
            {"topic": "OOP", "frequency": "high", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "medium", "difficulty": "easy"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "easy"},
            {"topic": "Aptitude", "frequency": "high", "difficulty": "medium"}
        ]
    },
    {
        "company": "Wipro",
        "role": "SDE Fresher",
        "interview_rounds": ["NLTH Test", "Technical Interview", "HR"],
        "tech_stack": ["Java", "Python", "SQL", "REST APIs"],
        "culture_notes": "Standard service-based rounds.",
        "difficulty_level": "Easy",
        "tips": ["Review basic Java concepts"],
        "common_mistakes": ["Not able to write basic SQL queries"],
        "topics": [
            {"topic": "Arrays", "frequency": "low", "difficulty": "easy"},
            {"topic": "Strings", "frequency": "medium", "difficulty": "easy"},
            {"topic": "OOP", "frequency": "high", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "medium", "difficulty": "easy"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "easy"},
            {"topic": "Networking", "frequency": "low", "difficulty": "easy"}
        ]
    },
    {
        "company": "Cognizant",
        "role": "SDE Fresher",
        "interview_rounds": ["SDET Test", "Technical Interview", "HR"],
        "tech_stack": ["Java", "Python", "SQL", "Selenium"],
        "culture_notes": "Focuses on software engineering and testing basics.",
        "difficulty_level": "Easy",
        "tips": ["Understand SDLC and STLC"],
        "common_mistakes": ["Ignoring testing concepts"],
        "topics": [
            {"topic": "OOP", "frequency": "high", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "high", "difficulty": "medium"},
            {"topic": "Strings", "frequency": "medium", "difficulty": "easy"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "easy"},
            {"topic": "Arrays", "frequency": "low", "difficulty": "easy"},
            {"topic": "Testing", "frequency": "high", "difficulty": "medium"}
        ]
    },
    {
        "company": "Flipkart",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round 1", "DSA Round 2", "Hiring Manager"],
        "tech_stack": ["Java", "Kafka", "Cassandra", "Redis"],
        "culture_notes": "Fast-paced e-commerce environment.",
        "difficulty_level": "Hard",
        "tips": ["Focus heavily on DP and Trees"],
        "common_mistakes": ["Not optimizing space complexity"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "hard"},
            {"topic": "Trees", "frequency": "high", "difficulty": "hard"},
            {"topic": "Graphs", "frequency": "high", "difficulty": "hard"},
            {"topic": "Dynamic Programming", "frequency": "high", "difficulty": "hard"},
            {"topic": "System Design", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Behavioral", "frequency": "low", "difficulty": "medium"}
        ]
    },
    {
        "company": "Walmart",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "Technical Round", "System Design", "HR"],
        "tech_stack": ["Java", "React", "MySQL", "Spark"],
        "culture_notes": "Scale is massive, performance matters.",
        "difficulty_level": "Medium",
        "tips": ["Know standard data structures inside out"],
        "common_mistakes": ["Failing to explain code clearly"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "Strings", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Dynamic Programming", "frequency": "medium", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "medium", "difficulty": "medium"},
            {"topic": "System Design", "frequency": "medium", "difficulty": "medium"}
        ]
    },
    {
        "company": "Adobe",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round", "CS Fundamentals", "HR"],
        "tech_stack": ["C++", "Python", "JavaScript", "REST APIs"],
        "culture_notes": "Strong focus on math and fundamentals.",
        "difficulty_level": "Medium",
        "tips": ["Revise OS and Pointers"],
        "common_mistakes": ["Forgetting CS fundamentals like paging/scheduling"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "high", "difficulty": "medium"},
            {"topic": "OS", "frequency": "high", "difficulty": "medium"},
            {"topic": "Networking", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Dynamic Programming", "frequency": "medium", "difficulty": "hard"},
            {"topic": "Behavioral", "frequency": "medium", "difficulty": "medium"}
        ]
    },
    {
        "company": "Salesforce",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "Technical Round 1", "Technical Round 2", "HR"],
        "tech_stack": ["Java", "Apex", "Salesforce Platform", "SQL"],
        "culture_notes": "Ohana culture, very collaborative.",
        "difficulty_level": "Medium",
        "tips": ["Showcase team player attitude"],
        "common_mistakes": ["Not knowing OOP well"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "OOP", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "medium", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Behavioral", "frequency": "high", "difficulty": "easy"},
            {"topic": "Graphs", "frequency": "low", "difficulty": "hard"}
        ]
    },
    {
        "company": "Uber",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round 1", "DSA Round 2", "System Design"],
        "tech_stack": ["Python", "Go", "Kafka", "PostgreSQL"],
        "culture_notes": "High bar for coding and architecture.",
        "difficulty_level": "Hard",
        "tips": ["Expect very hard graph questions"],
        "common_mistakes": ["Writing messy code"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "hard"},
            {"topic": "Graphs", "frequency": "high", "difficulty": "hard"},
            {"topic": "Dynamic Programming", "frequency": "high", "difficulty": "hard"},
            {"topic": "System Design", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "medium", "difficulty": "hard"},
            {"topic": "Behavioral", "frequency": "low", "difficulty": "medium"}
        ]
    },
    {
        "company": "Swiggy",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round", "Low Level Design", "HR"],
        "tech_stack": ["Python", "Java", "Kafka", "Redis", "MySQL"],
        "culture_notes": "Fast-paced startup culture.",
        "difficulty_level": "Medium",
        "tips": ["Practice Low Level Design thoroughly"],
        "common_mistakes": ["Messing up LLD rounds"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Graphs", "frequency": "medium", "difficulty": "medium"},
            {"topic": "OOP", "frequency": "high", "difficulty": "hard"},
            {"topic": "System Design", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Behavioral", "frequency": "low", "difficulty": "medium"}
        ]
    },
    {
        "company": "Razorpay",
        "role": "SDE Intern",
        "interview_rounds": ["OA", "DSA Round", "System Design", "Culture Fit HR"],
        "tech_stack": ["Python", "Node.js", "MySQL", "Redis", "AWS"],
        "culture_notes": "Fintech space, extreme focus on edge cases.",
        "difficulty_level": "Medium",
        "tips": ["Write clean, modular code in interviews"],
        "common_mistakes": ["Not handling null values and edge cases"],
        "topics": [
            {"topic": "Arrays", "frequency": "high", "difficulty": "medium"},
            {"topic": "Trees", "frequency": "medium", "difficulty": "medium"},
            {"topic": "SQL", "frequency": "high", "difficulty": "medium"},
            {"topic": "System Design", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Behavioral", "frequency": "medium", "difficulty": "medium"},
            {"topic": "Graphs", "frequency": "low", "difficulty": "medium"}
        ]
    }
]

def main():
    base_dir = "data"
    experiences_dir = os.path.join(base_dir, "interview_experiences")
    os.makedirs(experiences_dir, exist_ok=True)
    
    # 1. Update company_data.json
    company_data_path = os.path.join(base_dir, "company_data.json")
    
    existing_data = []
    if os.path.exists(company_data_path):
        with open(company_data_path, "r") as f:
            existing_data = json.load(f)
            
    # keep ADP if it's there
    adp_data = [c for c in existing_data if c["company"] == "ADP"]
    
    final_data = adp_data + COMPANIES
    
    with open(company_data_path, "w") as f:
        json.dump(final_data, f, indent=2)
        
    print("Updated company_data.json")
    
    # 2. Generate Interview Experiences
    difficulties = ["Easy", "Medium", "Hard"]
    outcomes = ["Selected", "Rejected", "Pending"]
    
    generic_questions = [
        "Explain your previous project.",
        "How do you handle conflict?",
        "Write code to reverse a string.",
        "Find the max element in an array.",
        "Explain ACID properties.",
        "Design a URL shortener.",
        "Implement a LRU Cache.",
        "Detect cycle in a directed graph.",
        "Find nth Fibonacci number using DP."
    ]
    
    for c in COMPANIES:
        slug = c["role"].lower().replace(" ", "_")
        filename = f"{c['company']}_{slug}.txt"
        filepath = os.path.join(experiences_dir, filename)
        
        # Build topic pool based on frequency
        topic_pool = []
        for t in c["topics"]:
            weight = 5 if t["frequency"] == "high" else 3 if t["frequency"] == "medium" else 1
            topic_pool.extend([t["topic"]] * weight)
            
        with open(filepath, "w") as f:
            num_entries = random.randint(10, 15)
            for i in range(num_entries):
                round_name = random.choice(c["interview_rounds"])
                num_topics = random.randint(1, 3)
                chosen_topics = random.sample(list(set(topic_pool)), min(num_topics, len(set(topic_pool))))
                # bias chosen topics towards the pool distribution by choosing repeatedly
                chosen_topics = []
                for _ in range(num_topics):
                    t = random.choice(topic_pool)
                    if t not in chosen_topics:
                        chosen_topics.append(t)
                
                questions = random.sample(generic_questions, random.randint(3, 5))
                
                f.write("---\n")
                f.write(f"Company: {c['company']} | Role: {c['role']} | Round: {round_name}\n")
                f.write(f"Questions asked: {', '.join(questions)}\n")
                f.write(f"Topics covered: {', '.join(chosen_topics)}\n")
                f.write(f"Difficulty: {random.choice(difficulties)}\n")
                f.write(f"Outcome: {random.choice(outcomes)}\n")
                f.write("---\n\n")
        
        print(f"Generated {filepath}")

if __name__ == "__main__":
    main()
