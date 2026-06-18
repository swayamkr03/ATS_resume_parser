import re

SKILLS = [
    # Programming languages
    "python",
    "java",
    "javascript",
    "typescript",
    "c",
    "c++",
    "c#",
    "go",
    "golang",
    "ruby",
    "php",
    "swift",
    "kotlin",
    "r",
    "scala",
    "bash",
    "shell scripting",

    # Web fundamentals
    "html",
    "css",
    "sass",
    "bootstrap",
    "tailwind",
    "responsive design",

    # Frontend
    "react",
    "next.js",
    "vue",
    "angular",
    "redux",

    # Backend and APIs
    "fastapi",
    "flask",
    "django",
    "node.js",
    "express.js",
    "spring boot",
    "rest api",
    "graphql",
    "api",
    "microservices",
    "backend",
    "server-side",
    "authentication",
    "authorization",
    "jwt",
    "oauth",

    # Databases
    "sql",
    "mysql",
    "postgresql",
    "mongodb",
    "sqlite",
    "redis",
    "elasticsearch",
    "database design",

    # Data science and ML
    "machine learning",
    "deep learning",
    "nlp",
    "natural language processing",
    "pandas",
    "numpy",
    "scikit-learn",
    "tensorflow",
    "pytorch",
    "matplotlib",
    "seaborn",
    "data analysis",
    "data visualization",
    "feature engineering",
    "model training",
    "classification",
    "regression",

    # AI and LLM
    "artificial intelligence",
    "llm",
    "large language models",
    "generative ai",
    "rag",
    "retrieval augmented generation",
    "langchain",
    "llamaindex",
    "openai",
    "hugging face",
    "transformers",
    "embeddings",
    "vector database",
    "prompt engineering",

    # Cloud and DevOps
    "aws",
    "azure",
    "gcp",
    "google cloud",
    "docker",
    "kubernetes",
    "ci/cd",
    "github actions",
    "jenkins",
    "linux",
    "nginx",
    "terraform",
    "serverless",
    "lambda",
    "ec2",
    "s3",

    # Testing
    "unit testing",
    "integration testing",
    "pytest",
    "selenium",
    "postman",
    "api testing",

    # Version control and tools
    "git",
    "github",
    "gitlab",
    "bitbucket",
    "jira",
    "confluence",
    "slack",
    "notion",
    "vs code",
    "visual studio code",

    # Technical support and operations
    "technical support",
    "customer support",
    "troubleshooting",
    "debugging",
    "log analysis",
    "logs",
    "monitoring",
    "incident management",
    "root cause analysis",
    "issue resolution",
    "ticketing",
    "sla",
    "api debugging",
    "system diagnostics",

    # Software engineering concepts
    "object oriented programming",
    "oop",
    "data structures",
    "algorithms",
    "design patterns",
    "system design",
    "scalability",
    "performance optimization",
    "clean code",
    "agile",
    "scrum"
]


def extract_skills(text: str)->list[str]:
    text=text.lower()
    found_skills=[]

    for skill in SKILLS:
        skill_lower=skill.lower()
        pattern =r"\b"+re.escape(skill_lower)+r"\b"

        if re.search(pattern, text):
            found_skills.append(skill)
    return found_skills

def compare_skills(resume_text : str,jd_text: str)->dict:
    resume_skills=extract_skills(resume_text)
    jd_skills=extract_skills(jd_text)

    missing_skills=[]
    matched_skills=[]

    for skill in jd_skills:
        if skill in resume_skills:
            matched_skills.append(skill)
        else:
            missing_skills.append(skill)

    if len(jd_skills)==0:
        ats_score=0
    else:
        ats_score=(len(matched_skills)/len(jd_skills))*100

    ats_score=round(ats_score,2)

    return{
        "resume_skills":resume_skills,
        "jd_skills":jd_skills,
        "matched_skills":matched_skills,
        "missing_skills":missing_skills,
        "ats_score":ats_score
    }
