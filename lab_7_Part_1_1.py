import random

def ali_baba_cave_trial(knows_password=True):
    # Alice randomly picks a path: A or B
    alice_path = random.choice(['A', 'B'])
    # Bob issues a random challenge: A or B
    bob_challenge = random.choice(['A', 'B'])

    if knows_password:
        # If Alice knows the password, she can always satisfy Bob's challenge
        success = True
    else:
        # Without the password, success only if her initial path matches Bob’s challenge
        success = (alice_path == bob_challenge)

    print(f"Alice entered: {alice_path}, Bob challenged: {bob_challenge}, Success: {success}")
    return success

# Example: run a single trial with an honest prover (knows the password)
ali_baba_cave_trial(knows_password=True)

# Example: run a single trial with a malicious prover (does not know the password)
ali_baba_cave_trial(knows_password=False)

