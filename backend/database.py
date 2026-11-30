import os
from pathlib import Path

import psycopg
from dotenv import load_dotenv


load_dotenv(Path(__file__).resolve().parents[1] / ".env")
DATABASE_URL = os.getenv("DATABASE_URL")

PROJECTS = [
    (
        "fetal-head-detection",
        1,
        "AI / MACHINE LEARNING",
        "Fetal Head Abnormality Detection",
        "Developed an AI-driven pipeline to detect fetal head abnormalities from ultrasound scans. Applied SPA-DE for image preprocessing to enhance region-of-interest clarity and improve image quality. Used Pix2PixHD GAN for synthetic data generation to balance the dataset and implemented segmentation using the UneXt architecture. Achieved an average IoU score of 75% (±2.34), demonstrating effective abnormality localization and reliable model performance.",
        ["SPA-DE", "Pix2PixHD", "UneXt", "GAN", "Image Segmentation"],
        "https://github.com/Iamaniketray/Fetal_Head_Abnormality_Detection",
    ),
    (
        "nit-jalandhar-website",
        2,
        "WEB DEVELOPMENT",
        "Website Development — NIT Jalandhar",
        "Developed a dynamic and responsive website for a research group at NIT Jalandhar. Contributed to both frontend and backend development.",
        ["HTML", "CSS", "JavaScript", "Python", "ReactJS"],
        "https://github.com/Iamaniketray/prototype",
    ),
    (
        "time-series-ets",
        3,
        "DATA ANALYSIS",
        "Time-Series ETS Decomposition",
        "Demonstrates ETS decomposition using Python to analyze time series data with additive and multiplicative models applied to International Airline Passengers dataset.",
        ["Python", "Pandas", "NumPy", "Matplotlib", "Statsmodels"],
        "https://github.com/Iamaniketray/Time-Series-ETS-Decomposition",
    ),
    (
        "chrono-ledger",
        4,
        "SOFTWARE ENGINEERING",
        "ChronoLedger",
        "Java-based desktop application built using JavaFX to manage and track time-stamped ledger entries in a secure and organized manner.",
        ["Java", "OOPs", "JavaFX", "Java Swing", "File Handling"],
        "https://github.com/Iamaniketray/Chronoledger",
    ),
    (
        "personal-portfolio",
        5,
        "WEB DEVELOPMENT",
        "Personal Portfolio Website",
        "Web developer with a strong foundation in HTML, CSS, and JavaScript, capable of creating responsive, accessible, and visually appealing websites that follow modern UI/UX principles. Knowledge in building academic and personal projects that demonstrate problem-solving skills, attention to detail, and clean coding practices. Proficient in transforming design concepts into functional interfaces while ensuring cross-browser compatibility and performance optimization. Passionate about continuous learning, keeping up with emerging web technologies, and applying technical skills to deliver effective solutions in a professional environment.",
        ["HTML", "CSS", "JavaScript", "Responsive UI"],
        None,
    ),
]


def get_connection():
    if not DATABASE_URL:
        raise RuntimeError("Set DATABASE_URL in the environment or portfolio-website/.env.")
    return psycopg.connect(DATABASE_URL, connect_timeout=3)


def initialize_database():
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS profile (
                id SMALLINT PRIMARY KEY CHECK (id = 1),
                name TEXT NOT NULL,
                role TEXT NOT NULL,
                location TEXT NOT NULL,
                summary TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS projects (
                slug TEXT PRIMARY KEY,
                display_order INTEGER NOT NULL,
                category TEXT NOT NULL,
                title TEXT NOT NULL,
                description TEXT NOT NULL,
                technologies TEXT[] NOT NULL,
                repository_url TEXT
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS contact_messages (
                id BIGSERIAL PRIMARY KEY,
                name TEXT NOT NULL,
                email TEXT NOT NULL,
                subject TEXT NOT NULL,
                message TEXT NOT NULL,
                created_at TIMESTAMPTZ NOT NULL DEFAULT CURRENT_TIMESTAMP
            )
            """
        )
        connection.execute(
            """
            INSERT INTO profile (id, name, role, location, summary)
            VALUES (
                1,
                'Aniket Kumar',
                'Cloud, DevOps, DevSecOps & AI/ML Engineer',
                'Begusarai, India',
                'A Computer Science engineer focused on cloud-native delivery and intelligent applications. I’ve completed a five-month Cloud Computing internship program and am currently undergoing AI training at Freelancer.'
            )
            ON CONFLICT (id) DO NOTHING
            """
        )
        with connection.cursor() as cursor:
            cursor.executemany(
                """
                INSERT INTO projects (
                    slug, display_order, category, title, description,
                    technologies, repository_url
                )
            VALUES (%s, %s, %s, %s, %s, %s, %s)
            ON CONFLICT (slug) DO NOTHING
            """,
            PROJECTS,
        )
