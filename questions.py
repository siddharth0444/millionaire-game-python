"""The quiz questions, from easiest to hardest, and the prize for each level.

Level 1 questions are asked for the first prize, level 2 for the second, and so on.
"""

QUESTIONS = [
    {
        "level": 1,
        "question": "Who is Shah Rukh Khan?",
        "options": ["WWE Wrestler", "Plumber", "Actor", "Astronaut"],
        "answer": "Actor",
        "fact": "His first film, Deewana, came out in 1992.",
    },
    {
        "level": 1,
        "question": "How many days are there in a week?",
        "options": ["5", "6", "7", "8"],
        "answer": "7",
        "fact": "Saturday, Sunday and Monday are named after Saturn, the Sun and the Moon.",
    },
    {
        "level": 1,
        "question": "Which animal is known as man's best friend?",
        "options": ["Cat", "Dog", "Horse", "Parrot"],
        "answer": "Dog",
        "fact": "Dogs are descended from wolves.",
    },
    {
        "level": 2,
        "question": "What is the capital of France?",
        "options": ["Berlin", "Paris", "Rome", "London"],
        "answer": "Paris",
        "fact": "Paris is also called the City of Light.",
    },
    {
        "level": 2,
        "question": "What is the capital of India?",
        "options": ["Mumbai", "Kolkata", "New Delhi", "Chennai"],
        "answer": "New Delhi",
        "fact": "Before 1911, the capital of British India was Kolkata.",
    },
    {
        "level": 2,
        "question": "What is the capital of Japan?",
        "options": ["Tokyo", "Kyoto", "Osaka", "Seoul"],
        "answer": "Tokyo",
        "fact": "Tokyo was called Edo until 1868.",
    },
    {
        "level": 3,
        "question": "Which planet is known as the Red Planet?",
        "options": ["Earth", "Venus", "Mars", "Jupiter"],
        "answer": "Mars",
        "fact": "Iron oxide, or rust, in the soil makes it look red.",
    },
    {
        "level": 3,
        "question": "Which planet is closest to the Sun?",
        "options": ["Venus", "Mercury", "Mars", "Earth"],
        "answer": "Mercury",
        "fact": "A year on Mercury lasts only 88 Earth days.",
    },
    {
        "level": 3,
        "question": "Which is the largest planet in the solar system?",
        "options": ["Saturn", "Neptune", "Earth", "Jupiter"],
        "answer": "Jupiter",
        "fact": "More than 1,000 Earths would fit inside it.",
    },
    {
        "level": 4,
        "question": "What is the largest mammal?",
        "options": ["Shark", "Blue Whale", "Elephant", "Giraffe"],
        "answer": "Blue Whale",
        "fact": "A blue whale can grow to about 30 metres long.",
    },
    {
        "level": 4,
        "question": "What is the tallest animal?",
        "options": ["Giraffe", "Elephant", "Camel", "Ostrich"],
        "answer": "Giraffe",
        "fact": "A giraffe has seven neck bones, the same number as a human.",
    },
    {
        "level": 4,
        "question": "How many legs does a spider have?",
        "options": ["6", "8", "10", "12"],
        "answer": "8",
        "fact": "Spiders are arachnids. Insects have six legs.",
    },
    {
        "level": 5,
        "question": "Who wrote 'Romeo and Juliet'?",
        "options": ["William Shakespeare", "Jane Austen", "Charles Dickens", "Homer"],
        "answer": "William Shakespeare",
        "fact": "The play is set in Verona, in Italy.",
    },
    {
        "level": 5,
        "question": "Who wrote India's national anthem?",
        "options": ["Bankim Chandra Chatterjee", "Sarojini Naidu", "Rabindranath Tagore", "Premchand"],
        "answer": "Rabindranath Tagore",
        "fact": "He won the Nobel Prize in Literature in 1913.",
    },
    {
        "level": 5,
        "question": "Who wrote the Harry Potter books?",
        "options": ["J. K. Rowling", "Roald Dahl", "Enid Blyton", "J. R. R. Tolkien"],
        "answer": "J. K. Rowling",
        "fact": "The first book came out in 1997.",
    },
    {
        "level": 6,
        "question": "What is the square root of 64?",
        "options": ["8", "10", "6", "12"],
        "answer": "8",
        "fact": "64 is also a cube: 4 x 4 x 4.",
    },
    {
        "level": 7,
        "question": "Which country is known as the Land of the Rising Sun?",
        "options": ["India", "South Korea", "Japan", "China"],
        "answer": "Japan",
        "fact": "Its own name, Nihon, means 'origin of the sun'.",
    },
    {
        "level": 8,
        "question": "Who painted the Mona Lisa?",
        "options": ["Claude Monet", "Pablo Picasso", "Leonardo da Vinci", "Vincent van Gogh"],
        "answer": "Leonardo da Vinci",
        "fact": "The painting hangs in the Louvre, in Paris.",
    },
    {
        "level": 9,
        "question": "What is the fastest land animal?",
        "options": ["Horse", "Lion", "Cheetah", "Elephant"],
        "answer": "Cheetah",
        "fact": "A cheetah can run at about 100 km/h in a short sprint.",
    },
    {
        "level": 10,
        "question": "Which ocean is the largest?",
        "options": ["Indian Ocean", "Pacific Ocean", "Atlantic Ocean", "Arctic Ocean"],
        "answer": "Pacific Ocean",
        "fact": "It covers about a third of the Earth's surface.",
    },
    {
        "level": 11,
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
