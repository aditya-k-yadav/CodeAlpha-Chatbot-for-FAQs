"""
FAQ dataset — CodeAlpha AI Internship Task 2
Topic: General Tech / Computer Science FAQs
Add or edit entries freely; the chatbot uses all of these.
"""

FAQS = [
    # Python
    {
        "question": "What is Python?",
        "answer": "Python is a high-level, interpreted programming language known for its simple syntax and readability. It supports multiple paradigms including procedural, object-oriented, and functional programming.",
    },
    {
        "question": "How do I install Python?",
        "answer": "Download the installer from https://python.org. On Windows, run the .exe and check 'Add Python to PATH'. On Mac/Linux, use 'brew install python' or your system package manager.",
    },
    {
        "question": "What is a virtual environment in Python?",
        "answer": "A virtual environment is an isolated Python environment that keeps project dependencies separate. Create one with: python -m venv env, then activate it with 'source env/bin/activate' (Linux/Mac) or 'env\\Scripts\\activate' (Windows).",
    },
    {
        "question": "What is pip?",
        "answer": "pip is Python's package installer. Use 'pip install package_name' to install libraries. You can also install from a requirements file: 'pip install -r requirements.txt'.",
    },
    # Machine Learning / AI
    {
        "question": "What is machine learning?",
        "answer": "Machine learning is a branch of AI where algorithms learn patterns from data without being explicitly programmed. It includes supervised learning, unsupervised learning, and reinforcement learning.",
    },
    {
        "question": "What is deep learning?",
        "answer": "Deep learning is a subset of machine learning that uses neural networks with many layers (deep neural networks) to learn complex representations of data. It powers image recognition, NLP, and generative AI.",
    },
    {
        "question": "What is overfitting?",
        "answer": "Overfitting occurs when a model learns the training data too well, including noise, and performs poorly on new data. Solutions include regularization, dropout, more training data, or cross-validation.",
    },
    {
        "question": "What is a neural network?",
        "answer": "A neural network is a computational model inspired by the human brain. It consists of layers of interconnected nodes (neurons) that process data and learn to recognize patterns.",
    },
    {
        "question": "What is the difference between AI and machine learning?",
        "answer": "AI is the broad field of making computers simulate intelligent behavior. Machine learning is a subset of AI where systems learn from data. Deep learning is a further subset of machine learning.",
    },
    # Data Science
    {
        "question": "What is data science?",
        "answer": "Data science is an interdisciplinary field that uses statistics, programming, and domain knowledge to extract insights from structured and unstructured data.",
    },
    {
        "question": "What is pandas?",
        "answer": "Pandas is a Python library for data manipulation and analysis. It provides DataFrame and Series structures for handling tabular data, similar to spreadsheets or SQL tables.",
    },
    {
        "question": "What is NumPy?",
        "answer": "NumPy is a Python library for numerical computing. It provides fast multi-dimensional array objects and mathematical functions, and is the foundation of most data science and ML libraries.",
    },
    {
        "question": "What is Matplotlib?",
        "answer": "Matplotlib is a Python plotting library used to create static, animated, and interactive visualizations like line charts, bar charts, histograms, and scatter plots.",
    },
    # Internship / CodeAlpha
    {
        "question": "What is CodeAlpha?",
        "answer": "CodeAlpha is a leading software development company that offers AI, web, and software internships. Interns gain real-world experience and receive certificates, recommendation letters, and placement support.",
    },
    {
        "question": "How many tasks do I need to complete?",
        "answer": "You need to complete at least 2 out of the 4 tasks assigned in your domain. Submitting only 1 task is considered incomplete and certificates will not be issued.",
    },
    {
        "question": "How do I submit my internship task?",
        "answer": "Upload your source code to GitHub in a repo named 'CodeAlpha_ProjectName', post a video on LinkedIn with the GitHub link, then submit using the form shared in your WhatsApp group.",
    },
    {
        "question": "What certificate will I receive?",
        "answer": "Upon successful completion you receive an Internship Offer Letter, a QR-verified Completion Certificate, a Unique ID Certificate, and optionally a Letter of Recommendation based on performance.",
    },
    # General CS
    {
        "question": "What is an API?",
        "answer": "API stands for Application Programming Interface. It is a set of rules that allows different software applications to communicate with each other, typically over HTTP using JSON or XML.",
    },
    {
        "question": "What is Git?",
        "answer": "Git is a distributed version control system that tracks changes in source code during software development. It lets multiple developers collaborate and maintains a full history of every change.",
    },
    {
        "question": "What is GitHub?",
        "answer": "GitHub is a cloud-based platform for hosting Git repositories. It provides collaboration features like pull requests, issues, and GitHub Actions for CI/CD pipelines.",
    },
    {
        "question": "What is object-oriented programming?",
        "answer": "OOP is a programming paradigm that organizes code into objects containing data (attributes) and behavior (methods). Key principles are encapsulation, inheritance, polymorphism, and abstraction.",
    },
    {
        "question": "What is the difference between a list and a tuple in Python?",
        "answer": "Lists are mutable (can be changed after creation) and use square brackets []. Tuples are immutable (cannot be changed) and use parentheses (). Tuples are faster and used for fixed collections.",
    },
]
