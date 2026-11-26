# Παιχνίδι γνώσεων για τους 12 θεούς του Ολύμπου

gods = {
    "Δίας": [
        {"question": "Ποιος είναι ο βασιλιάς των θεών;", "choices": ["Άρης", "Δίας", "Ποσειδώνας"], "answer": "Δίας"},
        {"question": "Ποιο σύμβολο έχει ο Δίας;", "choices": ["Κεραυνός", "Τρίαινα", "Κράνος"], "answer": "Κεραυνός"},
        {"question": "Ποια είναι η θεά του γάμου;", "choices": ["Ήρα", "Άρτεμη", "Αθηνά"], "answer": "Ήρα"},
        {"question": "Πού κατοικεί ο Δίας;", "choices": ["Όλυμπος", "Ήλιος", "Άδης"], "answer": "Όλυμπος"},
        {"question": "Ποιος είναι πατέρας του Δία;", "choices": ["Κρόνος", "Πλούτωνας", "Ήφαιστος"], "answer": "Κρόνος"}
    ],
    "Ποσειδώνας": [
        {"question": "Ποιος είναι ο θεός της θάλασσας;", "choices": ["Άρης", "Ποσειδώνας", "Ερμής"], "answer": "Ποσειδώνας"},
        {"question": "Ποιο εργαλείο χρησιμοποιεί ο Ποσειδώνας;", "choices": ["Τρίαινα", "Κεραυνός", "Δόρυ"], "answer": "Τρίαινα"},
        {"question": "Ποιος αδερφός του Δία είναι;", "choices": ["Άδης", "Ήφαιστος", "Άρης"], "answer": "Άδης"},
        {"question": "Ποια είναι η σύζυγος του Ποσειδώνα;", "choices": ["Αμφιτρίτη", "Δήμητρα", "Περσεφόνη"], "answer": "Αμφιτρίτη"},
        {"question": "Σε τι μορφή τιμάται ο Ποσειδώνας;", "choices": ["Θάλασσα", "Ήλιος", "Έδαφος"], "answer": "Θάλασσα"}
    ],
    # Μπορείς να συμπληρώσεις ανάλογα για όλους τους θεούς
}

def play_god_quiz(god, questions):
    print(f"Παιχνίδι για τον θεό: {god}")
    score = 0
    for q in questions:
        print(q["question"])
        for i, choice in enumerate(q["choices"], 1):
            print(f"{i}. {choice}")
        answer = input("Επέλεξε την απάντησή σου (αριθμό): ")
        if answer.isdigit() and 1 <= int(answer) <= len(q["choices"]):
            if q["choices"][int(answer)-1] == q["answer"]:
                score += 1
            else:
                print("Λάθος απάντηση. Ξαναπροσπάθησε αυτόν τον θεό")
                return False
        else:
            print("Μη έγκυρη επιλογή. Ξαναπροσπάθησε αυτόν τον θεό")
            return False
    if score == len(questions):
        print(f"Συγχαρητήρια! Πέρασες τον θεό {god}\n")
        return True
    else:
        print(f"Δεν τα κατάφερες. Ξαναδοκίμασε τον θεό {god}\n")
        return False

def main():
    for god, questions in gods.items():
        success = False
        while not success:
            success = play_god_quiz(god, questions)
    print("Μπράβο! Κατάκτησες και τους 12 Θεούς του Ολύμπου")

if __name__ == "__main__":
    main()
