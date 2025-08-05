voted_users = set()
vote_counts = dict()

while True:
    voters_name = input("Enter your name (or type 'exit' to quit): ")

    if voters_name == 'exit':
        break
    if voters_name in voted_users:
        print("You have already voted.")
        continue

    vote = input("Enter your vote ('MUFC' / 'MCFC'): ")

    if vote not in ['MUFC', 'MCFC']:
        print("Invalid vote. Try again.")
        continue

    voted_users.add(voters_name)

    if vote not in vote_counts:
        vote_counts[vote] = 1
    else:
        vote_counts[vote] += 1

    print("Thank you for voting!")

print("=========== VOTING RESULTS ===========")
for vote, count in vote_counts.items():
    print(f"{vote}: {count} vote(s)")

# Determine the winner
mufc_votes = vote_counts.get('MUFC', 0)
mcfc_votes = vote_counts.get('MCFC', 0)

if mufc_votes > mcfc_votes:
    print("Manchester is red ❤️")
elif mcfc_votes > mufc_votes:
    print("Manchester is blue 🩵")
else:
    print("Manchester is red ❤️ and blue 🩵 (It's a tie!)")
print("Thank you for participating in the vote!")