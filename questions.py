"""The quiz questions, from easiest to hardest, and the prize for each one."""

QUESTIONS = [
    {
        "question": "Who is Shah Rukh Khan?",
        "options": ["WWE Wrestler", "Plumber", "Actor", "Astronaut"],
        "answer": "Actor",
        "fact": "His first film, Deewana, came out in 1992.",
    },
    {
        "question": "What is the capital of France?",
        "options": ["Berlin", "Paris", "Rome", "London"],
        "answer": "Paris",
        "fact": "Paris is also called the City of Light.",
    },
    {
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Venus", "Mars", "Jupiter"],
        "answer": "Mars",
        "fact": "Iron oxide, or rust, in the soil makes it look red.",
    },
    {
        "question": "What is the largest mammal?",
        "options": ["Shark", "Blue Whale", "Elephant", "Giraffe"],
        "answer": "Blue Whale",
        "fact": "A blue whale can grow to about 30 metres long.",
    },
    {
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["William Shakespeare", "Jane Austen", "Charles Dickens", "Homer"],
        "answer": "William Shakespeare",
        "fact": "The play is set in Verona, in Italy.",
    },
    {
        "question": "What is the square root of 64?",
        "options": ["8", "10", "6", "12"],
        "answer": "8",
        "fact": "64 is also a cube: 4 x 4 x 4.",
    },
    {
        "question": "Which country is known as the Land of the Rising Sun?",
        "options": ["India", "South Korea", "Japan", "China"],
        "answer": "Japan",
        "fact": "Its own name, Nihon, means 'origin of the sun'.",
    },
    {
        "question": "Who painted the Mona Lisa?",
        "options": ["Claude Monet", "Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh"],
        "answer": "Leonardo da Vinci",
        "fact": "The painting hangs in the Louvre, in Paris.",
    },
    {
        "question": "What is the fastest land animal?",
        "options": ["Horse", "Lion", "Cheetah", "Elephant"],
        "answer": "Cheetah",
        "fact": "A cheetah can run at about 100 km/h in a short sprint.",
    },
    {
        "question": "Which ocean is the largest?",
        "options": ["Indian Ocean", "Pacific Ocean", "Atlantic Ocean", "Arctic Ocean"],
        "answer": "Pacific Ocean",
        "fact": "It covers about a third of the Earth's surface.",
    },
    {
        "question": "What is the smallest country in the world?",
        "options": ["San Marino", "Vatican City", "Monaco", "Liechtenstein"],
        "answer": "Vatican City",
        "fact": "It covers about half a square kilometre, inside Rome.",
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
