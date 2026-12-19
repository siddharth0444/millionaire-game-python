"""The quiz questions, from easiest to hardest, and the prize for each one."""

QUESTIONS = [
    {
        "question": "Who is Shah Rukh Khan?",
        "options": ["WWE Wrestler", "Plumber", "Actor", "Astronaut"],
        "answer": "Actor",
    },
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Paris", "Rome", "London"],
        "answer": "Paris",
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Venus", "Mars", "Jupiter"],
        "answer": "Mars",
    },
    {
        "question": "What is the largest mammal?",
        "options": ["Shark", "Blue Whale", "Elephant", "Giraffe"],
        "answer": "Blue Whale",
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["William Shakespeare", "Jane Austen", "Charles Dickens", "Homer"],
        "answer": "William Shakespeare",
    },
    {
        "question": "What is the square root of 64?",
        "options": ["8", "10", "6", "12"],
        "answer": "8",
    },
    {
        "question": "Which country is known as the Land of the Rising Sun?",
        "options": ["India", "South Korea", "Japan", "China"],
        "answer": "Japan",
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["Claude Monet", "Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh"],
        "answer": "Leonardo da Vinci",
    },
    {
        "question": "What is the fastest land animal?",
        "options": ["Horse", "Lion", "Cheetah", "Elephant"],
        "answer": "Cheetah",
    },
    {
        "question": "Which ocean is the largest?",
        "options": ["Indian Ocean", "Pacific Ocean", "Atlantic Ocean", "Arctic Ocean"],
        "answer": "Pacific Ocean",
    },
    {
        "question": "What is the smallest country in the world?",
        "options": ["San Marino", "Vatican City", "Monaco", "Liechtenstein"],
        "answer": "Vatican City",
    },
]

PRIZES = [
    100_000,
    320_000,
    400_000,
    450_000,
    500_000,
    1_000_000,
    2_000_000,
    3_000_000,
    4_000_000,
    5_000_000,
    6_000_000,
]

# Once a player wins one of these prizes, a wrong answer can't take it away
SAFE_PRIZES = [450_000, 3_000_000]
