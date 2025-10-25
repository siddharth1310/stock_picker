# In-built packages (Standard Library modules)
import os
import re
import sys
import warnings
from datetime import datetime

# External packages

# Our Own Imports
from .crew import StockPicker

# Suppress unwanted syntax warnings from certain third-party modules
warnings.filterwarnings("ignore", category = SyntaxWarning, module = "pysbd")

# Create a local output directory if it doesn't exist (used for CrewAI outputs)
os.makedirs("output", exist_ok = True)

def run():
    """
    Run the crew.
    """    
    try:
        print("\n" + "="*60)
        print("📊 STOCK PICKER - Investment Research Assistant")
        print("="*60 + "\n")

        user_name = input("👤 Enter your name: ").strip()
        while not user_name:
            user_name = input("⚠️  Name cannot be empty. Please enter your name: ").strip()

        sector = input("📌 Enter the sector you want to invest in (e.g., Technology, Healthcare): ").strip()
        while not sector:
            sector = input("⚠️  Sector cannot be empty. Please enter a valid sector: ").strip()

        number_of_companies = input("🔢 How many companies should we analyze? ").strip()
        while not number_of_companies.isdigit() or int(number_of_companies) <= 0:
            number_of_companies = input("⚠️  Please enter a valid positive number: ").strip()

        recipient_email = input("📧 Enter your email address to receive the report: ").strip()
        email_pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        while not re.match(email_pattern, recipient_email):
            recipient_email = input("⚠️  Invalid email format. Please enter a valid email: ").strip()

        print("\n" + "="*60)
        print(f"✅ Thanks {user_name}! Starting analysis...")
        print("="*60 + "\n")
        
        inputs = {
            "sector" : sector, 
            "number_of_companies" : number_of_companies, 
            "recipient_name" : user_name, 
            "recipient_email" : recipient_email, 
            "current_year" : str(datetime.now().year)
            }
        
        result = StockPicker().crew().kickoff(inputs = inputs)
        
        # Print the result
        print("\n\n=== FINAL DECISION ===\n\n")
        print(result.raw, type(result.raw))
        
    except Exception as e:
        raise Exception(f"An error occurred while running the crew: {e}")


def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "topic": "AI LLMs",
        'current_year': str(datetime.now().year)
    }
    try:
        StockPicker().crew().train(n_iterations=int(sys.argv[1]), filename=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        StockPicker().crew().replay(task_id=sys.argv[1])

    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "topic": "AI LLMs",
        "current_year": str(datetime.now().year)
    }
    
    try:
        StockPicker().crew().test(n_iterations=int(sys.argv[1]), eval_llm=sys.argv[2], inputs=inputs)

    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")
