# Mini Project 8: Voting System
# Concepts: Dictionary, Loop
# Count votes for candidates.
# Requirements:
# Store candidates and votes
# Add vote
# Display winner

# -- Stored candidates
candidates = {}
voted      = set()
# -- Add candidate
def add_candidate(candidates, name):
    if name.lower() in [c.lower() for c in candidates]:
        print("="*50)
        print(f"  '{name}' already exists.")
        print("="*50)
    else:
        candidates[name] = 0
        print("="*50)
        print(f"  '{name}' added successfully.")
        print("="*50)
    return candidates


# -- Cast vote
def cast_vote(candidates, voted, voter_name, candidate_name):
    if voter_name in voted:
        print("="*50)
        print(f"  '{voter_name}' has already voted.")
        print("="*50)
        return

    match = None
    for c in candidates:
        if c.lower() == candidate_name.lower():
            match = c
            break

    if match is None:
        print("="*50)
        print(f"  Candidate '{candidate_name}' not found.")
        print("="*50)
    else:
        candidates[match] += 1
        voted.add(voter_name)
        print("="*50)
        print(f"  '{voter_name}' voted for '{match}' successfully.")
        print("="*50)


# -- Display results
def display_results(candidates):
    if not candidates:
        print("="*50)
        print("  No candidates found.")
        print("="*50)
        return

    total_votes = sum(candidates.values())

    print("\n" + "="*55)
    print(f"{'VOTING RESULTS':^55}")
    print("="*55)
    print(f"  {'#':<5} {'Candidate':<20} {'Votes':>8} {'Percentage':>12}")
    print("-"*55)
    for index, (name, votes) in enumerate(
        sorted(candidates.items(), key=lambda x: x[1], reverse=True), start=1
    ):
        percentage = (votes / total_votes * 100) if total_votes > 0 else 0
        bar        = " " * int(percentage // 5)
        print(f"  {index:<5} {name:<20} {votes:>8} {percentage:>11.1f}%  {bar}")
    print("-"*55)
    print(f"  {'Total Votes':<20} {total_votes:>8}")
    print("="*55)


# -- Display winner
def display_winner(candidates, voted):
    if not candidates:
        print("="*50)
        print("  No candidates found.")
        print("="*50)
        return

    if sum(candidates.values()) == 0:
        print("="*50)
        print("  No votes cast yet.")
        print("="*50)
        return

    max_votes = max(candidates.values())
    winners   = [name for name, votes in candidates.items() if votes == max_votes]

    print("\n" + "="*50)
    if len(winners) > 1:
        print(f"{' IT IS A TIE!':^50}")
        print("="*50)
        for winner in winners:
            print(f"  {winner} — {max_votes} votes")
    else:
        print(f"{'  WINNER ANNOUNCEMENT':^50}")
        print("="*50)
        print(f"  Winner     : {winners[0]}")
        print(f"  Votes      : {max_votes}")
        print(f"  Total Voters : {len(voted)}")
    print("="*50)


# -- Display all candidates
def display_candidates(candidates):
    if not candidates:
        print("="*50)
        print("  No candidates found.")
        print("="*50)
    else:
        print("\n" + "="*40)
        print(f"  {'#':<5} {'Candidate':<20}")
        print("-"*40)
        for index, name in enumerate(candidates, start=1):
            print(f"  {index:<5} {name:<20}")
        print("="*40)



if __name__ == "__main__":
    running = True

    add_candidate(candidates, "Kamal")
    add_candidate(candidates, "Karim")
    add_candidate(candidates, "Kousar")

    while running:
        print("\n" + "="*50)
        print(f"{'VOTING SYSTEM':^50}")
        print("="*50)
        print("   1. Add Candidate")
        print("   2. Display Candidates")
        print("   3. Cast Vote")
        print("   4. Display Results")
        print("   5. Display Winner")
        print("   6. Exit")
        print("="*50)
        choice = input("   Select an option: ")

        if choice == "1":
            name = input("   Enter candidate name : ")
            add_candidate(candidates, name)

        elif choice == "2":
            display_candidates(candidates)

        elif choice == "3":
            voter_name     = input("   Enter your name      : ")
            print()
            display_candidates(candidates)
            candidate_name = input("   Vote for candidate   : ")
            cast_vote(candidates, voted, voter_name, candidate_name)

        elif choice == "4":
            display_results(candidates)

        elif choice == "5":
            display_winner(candidates, voted)

        elif choice == "6":
            print("="*50)
            print("  Thank you for participating!")
            print("="*50)
            running = False

        else:
            print("="*50)
            print("  Invalid option. Choose 1 to 6.")
            print("="*50)


            