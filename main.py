questions=[
    ("Which planet is known as the Red Planet?",
     ["A) Venus", "B) Mars", "C) Jupiter", "D) Mercury"], "B"),

    ("What is the capital city of France?",
     ["A) Rome", "B) Madrid", "C) Paris", "D) Berlin"], "C"),

    ("Which animal is known as the “King of the Jungle”?",
     ["A) Tiger", "B) Elephant", "C) Lion", "D) Leopard"], "C"),

    ("What is the largest ocean on Earth?",
     ["A) Atlantic Ocean", "B) Pacific Ocean", "C) Indian Ocean", "D) Arctic Ocean"], "B"),

    ("Who wrote the play Romeo and Juliet?",
     ["A) Charles Dickens", "B) Mark Twain", "C) Leo Tolstoy", "D) William Shakespeare"], "D")
]

prizes=[100, 500, 1000, 5000, 10000]

money=0

for i in range(len(questions)):
    q, options, correct=questions[i]
    print("\nQuestion", i+1, "-", prizes[i], "$")
    print(q)
    for o in options:
        print(o)

    while True:
        try:
            ans=input("Your answer (A/B/C/D): ").lower()
            if ans not in ["a","b","c","d"]:
                raise ValueError()
            break
        except:
            print("Error")

    if ans==correct.lower():
        money=prizes[i]
        print("Correct! Current amount:", money)
    else:
        print("Wrong! Correct answer:", correct)
        print("You leave with:", money)
        break

print("\nGame over. Total money:", money)