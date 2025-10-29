# Seed data for the quantitative aptitude platform
import asyncio
from motor.motor_asyncio import AsyncIOMotorClient
import os
from dotenv import load_dotenv
from pathlib import Path

ROOT_DIR = Path(__file__).parent
load_dotenv(ROOT_DIR / '.env')

mongo_url = os.environ['MONGO_URL']
client = AsyncIOMotorClient(mongo_url)
db = client[os.environ['DB_NAME']]

TOPICS_DATA = [
    {"id": "number-systems", "name": "Number Systems", "description": "Learn about natural, whole, integers, rational, and irrational numbers", "icon": "Hash", "lessons_count": 5, "challenges_count": 10},
    {"id": "hcf-lcm", "name": "HCF and LCM", "description": "Master the concepts of Highest Common Factor and Least Common Multiple", "icon": "Binary", "lessons_count": 4, "challenges_count": 8},
    {"id": "decimals-fractions", "name": "Decimals & Fractions", "description": "Understanding decimal numbers and fractional operations", "icon": "Percent", "lessons_count": 5, "challenges_count": 10},
    {"id": "simplification", "name": "Simplification", "description": "Simplify complex arithmetic expressions using BODMAS", "icon": "Calculator", "lessons_count": 4, "challenges_count": 12},
    {"id": "square-cube-roots", "name": "Square & Cube Roots", "description": "Calculate and estimate square roots and cube roots", "icon": "Square", "lessons_count": 4, "challenges_count": 8},
    {"id": "average", "name": "Average", "description": "Find mean, weighted average, and solve related problems", "icon": "BarChart3", "lessons_count": 4, "challenges_count": 10},
    {"id": "ages", "name": "Problems on Ages", "description": "Solve age-related word problems using equations", "icon": "Users", "lessons_count": 3, "challenges_count": 8},
    {"id": "percentage", "name": "Percentage", "description": "Calculate percentages, percentage change, and applications", "icon": "TrendingUp", "lessons_count": 5, "challenges_count": 12},
    {"id": "profit-loss", "name": "Profit & Loss", "description": "Calculate profit, loss, cost price, and selling price", "icon": "DollarSign", "lessons_count": 5, "challenges_count": 12},
    {"id": "ratio-proportion", "name": "Ratio & Proportion", "description": "Understanding ratios, proportions, and their applications", "icon": "Scale", "lessons_count": 5, "challenges_count": 10},
    {"id": "partnership", "name": "Partnership", "description": "Solve partnership and investment distribution problems", "icon": "Handshake", "lessons_count": 3, "challenges_count": 8},
    {"id": "time-work", "name": "Time & Work", "description": "Calculate work done, efficiency, and time to complete tasks", "icon": "Clock", "lessons_count": 5, "challenges_count": 12},
    {"id": "time-distance", "name": "Time & Distance", "description": "Speed, distance, time calculations and relative speed", "icon": "Gauge", "lessons_count": 5, "challenges_count": 12},
    {"id": "trains", "name": "Problems on Trains", "description": "Special cases of time and distance with trains", "icon": "Train", "lessons_count": 3, "challenges_count": 8},
    {"id": "boats-streams", "name": "Boats & Streams", "description": "Calculate speed in still water, upstream, and downstream", "icon": "Ship", "lessons_count": 3, "challenges_count": 8},
    {"id": "alligation", "name": "Alligation or Mixture", "description": "Solve mixture and alligation problems", "icon": "Beaker", "lessons_count": 3, "challenges_count": 8},
    {"id": "simple-interest", "name": "Simple Interest", "description": "Calculate simple interest, principal, rate, and time", "icon": "Wallet", "lessons_count": 4, "challenges_count": 10},
    {"id": "compound-interest", "name": "Compound Interest", "description": "Calculate compound interest and related problems", "icon": "PiggyBank", "lessons_count": 4, "challenges_count": 10},
    {"id": "area-volume", "name": "Area & Volume", "description": "Calculate area and volume of geometric shapes", "icon": "Box", "lessons_count": 6, "challenges_count": 15},
    {"id": "permutations", "name": "Permutations & Combinations", "description": "Arrangements and selections in different scenarios", "icon": "Shuffle", "lessons_count": 5, "challenges_count": 12},
    {"id": "probability", "name": "Probability", "description": "Calculate probability of events and outcomes", "icon": "Dice1", "lessons_count": 4, "challenges_count": 10},
    {"id": "calendar", "name": "Calendar", "description": "Find day of the week and date calculations", "icon": "Calendar", "lessons_count": 3, "challenges_count": 8},
    {"id": "clocks", "name": "Clocks", "description": "Angle between clock hands and time calculations", "icon": "Clock3", "lessons_count": 3, "challenges_count": 8},
    {"id": "data-interpretation", "name": "Data Interpretation", "description": "Analyze tables, bar graphs, pie charts, and line graphs", "icon": "PieChart", "lessons_count": 6, "challenges_count": 15},
]

SAMPLE_LESSONS = [
    {
        "id": "number-systems-1",
        "topic_id": "number-systems",
        "title": "Introduction to Number Systems",
        "content": "Numbers are mathematical objects used for counting, measuring, and labeling. The number system is a writing system for expressing numbers. There are various types of number systems in mathematics:\n\n**Natural Numbers (N):** Counting numbers starting from 1 (1, 2, 3, 4...)\n\n**Whole Numbers (W):** Natural numbers including zero (0, 1, 2, 3...)\n\n**Integers (Z):** All whole numbers and their negatives (...-3, -2, -1, 0, 1, 2, 3...)\n\n**Rational Numbers (Q):** Numbers that can be expressed as p/q where p and q are integers and q ≠ 0\n\n**Irrational Numbers:** Numbers that cannot be expressed as a simple fraction (π, √2, e...)",
        "examples": [
            {"problem": "Which of these is a natural number?", "solution": "0 is not a natural number. 1, 2, 3 are natural numbers.", "answer": "Natural numbers start from 1"},
            {"problem": "Is -5 an integer?", "solution": "Yes, -5 is an integer as integers include negative whole numbers.", "answer": "Yes"}
        ],
        "tips": [
            "Remember: All natural numbers are whole numbers, but not all whole numbers are natural numbers (0 is whole but not natural)",
            "Every integer is a rational number (can be written as n/1)",
            "√2, √3, π are common irrational numbers - memorize these!"
        ],
        "order": 1
    },
    {
        "id": "percentage-1",
        "topic_id": "percentage",
        "title": "Introduction to Percentages",
        "content": "A percentage is a number or ratio expressed as a fraction of 100. It is denoted using the percent sign '%'.\n\n**Basic Formula:**\nPercentage = (Part/Whole) × 100\n\n**Converting Fractions to Percentages:**\nMultiply the fraction by 100\n\n**Converting Percentages to Fractions:**\nDivide by 100\n\n**Quick Conversion Tips:**\n• 1/2 = 50%\n• 1/4 = 25%\n• 3/4 = 75%\n• 1/5 = 20%\n• 1/10 = 10%",
        "examples": [
            {"problem": "What is 25% of 200?", "solution": "25% of 200 = (25/100) × 200 = 50", "answer": "50"},
            {"problem": "If 30 out of 120 students passed, what is the pass percentage?", "solution": "Pass % = (30/120) × 100 = 25%", "answer": "25%"}
        ],
        "tips": [
            "To find 10% of any number, just move the decimal one place to the left",
            "To find 5%, find 10% and divide by 2",
            "To find 15%, find 10% and add half of 10%",
            "Remember: Percentage increase = [(New - Old)/Old] × 100"
        ],
        "order": 1
    }
]

SAMPLE_CHALLENGES = [
    {
        "id": "number-systems-c1",
        "topic_id": "number-systems",
        "question": "Which of the following is NOT a rational number?",
        "options": ["0.5", "√16", "√7", "3/4"],
        "correct_answer": 2,
        "explanation": "√7 is an irrational number because it cannot be expressed as a simple fraction. All other options can be expressed as fractions: 0.5 = 1/2, √16 = 4 = 4/1, 3/4 is already a fraction.",
        "difficulty": "easy",
        "time_limit": 60
    },
    {
        "id": "number-systems-c2",
        "topic_id": "number-systems",
        "question": "What is the smallest prime number?",
        "options": ["0", "1", "2", "3"],
        "correct_answer": 2,
        "explanation": "2 is the smallest prime number. A prime number is a natural number greater than 1 that has no positive divisors other than 1 and itself. 0 and 1 are not considered prime numbers.",
        "difficulty": "easy",
        "time_limit": 45
    },
    {
        "id": "percentage-c1",
        "topic_id": "percentage",
        "question": "If the price of a shirt is increased from ₹500 to ₹600, what is the percentage increase?",
        "options": ["10%", "15%", "20%", "25%"],
        "correct_answer": 2,
        "explanation": "Percentage increase = [(New - Old)/Old] × 100 = [(600-500)/500] × 100 = (100/500) × 100 = 20%",
        "difficulty": "medium",
        "time_limit": 90
    },
    {
        "id": "percentage-c2",
        "topic_id": "percentage",
        "question": "What is 35% of 280?",
        "options": ["88", "92", "98", "102"],
        "correct_answer": 2,
        "explanation": "35% of 280 = (35/100) × 280 = 0.35 × 280 = 98",
        "difficulty": "easy",
        "time_limit": 60
    },
    {
        "id": "time-work-c1",
        "topic_id": "time-work",
        "question": "A can complete a work in 12 days and B can complete the same work in 18 days. If they work together, in how many days will they complete the work?",
        "options": ["6 days", "7.2 days", "8 days", "9 days"],
        "correct_answer": 1,
        "explanation": "A's one day work = 1/12, B's one day work = 1/18. Combined = 1/12 + 1/18 = (3+2)/36 = 5/36. So they will complete in 36/5 = 7.2 days",
        "difficulty": "medium",
        "time_limit": 120
    }
]

async def seed_database():
    print("Seeding database...")
    
    # Clear existing data
    await db.topics.delete_many({})
    await db.lessons.delete_many({})
    await db.challenges.delete_many({})
    
    # Insert topics
    await db.topics.insert_many(TOPICS_DATA)
    print(f"Inserted {len(TOPICS_DATA)} topics")
    
    # Insert sample lessons
    await db.lessons.insert_many(SAMPLE_LESSONS)
    print(f"Inserted {len(SAMPLE_LESSONS)} sample lessons")
    
    # Insert sample challenges
    await db.challenges.insert_many(SAMPLE_CHALLENGES)
    print(f"Inserted {len(SAMPLE_CHALLENGES)} sample challenges")
    
    print("Database seeded successfully!")
    client.close()

if __name__ == "__main__":
    asyncio.run(seed_database())
