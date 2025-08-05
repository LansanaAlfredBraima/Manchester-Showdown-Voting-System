PRACTICE PROJECT

# Manchester Showdown Voting System

A simple Python command-line voting system where users can vote for their favorite Manchester football club — **MUFC (Manchester United)** or **MCFC (Manchester City)**.  
The program ensures that each user can only vote once and displays the final results along with the winner.


## Features
- Accepts votes for either **MUFC** or **MCFC**.
- Prevents duplicate voting by storing voter names.
- Displays total votes for each team.
- Declares the winner (or a tie if votes are equal).


## How It Works
1. The program prompts the user to enter their name.
2. If the name has already voted, the user is informed and cannot vote again.
3. The user chooses between:
   - `MUFC` (Manchester United)
   - `MCFC` (Manchester City)
4. Invalid votes are rejected, and the user is prompted to try again.
5. Voting continues until a user types `exit`.
6. The system displays the voting results and declares the winner.


## Example Run
Enter your name (or type 'exit' to quit): Alfred
Enter your vote ('MUFC' / 'MCFC'): MUFC
Thank you for voting!


Enter your name (or type 'exit' to quit): Nusaibatu
Enter your vote ('MUFC' / 'MCFC'): MCFC
Thank you for voting!

Enter your name (or type 'exit' to quit): Alfred
You have already voted.

Enter your name (or type 'exit' to quit): exit

## RESULT
=========== VOTING RESULTS ===========
MUFC: 1 vote(s)
MCFC: 1 vote(s)
Manchester is red ❤️ and blue 🩵 (It's a tie!)
Thank you for participating in the vote!



## Requirements
- Python 3.x

## How to Run
1. Save the script as `manchester_voting.py`.
2. Open a terminal or command prompt.
3. Run:
   ```bash
   python manchester_voting.py


## Author
Lansna Alfred Braima

## Year Published
2025
