# Simple AI Facts Program in Python

# Store facts as key-value pairs
facts = {
    "ravi": "student",
    "apple": "fruit",
    "dog": "animal",
    "rose": "flower"
}

def add_fact(subject, predicate):
    """Add a new fact to the knowledge base."""
    facts[subject.lower()] = predicate.lower()
    print(f"✅ Added fact: {subject.title()} is a {predicate}.")

def query_fact(subject):
    """Query a fact from the knowledge base."""
    subject = subject.lower()
    if subject in facts:
        print(f"💡 Fact: {subject.title()} is a {facts[subject]}.")
    else:
        print(f"❌ Sorry, I don’t have any fact about '{subject.title()}'.")
        
def show_all_facts():
    """Display all stored facts."""
    print("\n📘 Knowledge Base:")
    for subject, predicate in facts.items():
        print(f" - {subject.title()} is a {predicate}.")
    print()


# ---- Example Usage ----
while True:
    print("\n--- Simple Facts System ---")
    print("1. Add a fact")
    print("2. Query a fact")
    print("3. Show all facts")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        s = input("Enter subject: ")
        p = input("Enter what it is (predicate): ")
        add_fact(s, p)
    elif choice == "2":
        s = input("Enter subject to query: ")
        query_fact(s)
    elif choice == "3":
        show_all_facts()
    elif choice == "4":
        print("👋 Exiting program.")
        break
    else:
        print("Invalid choice. Try again.")
