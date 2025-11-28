import random

def simulate_zkp(trials=20, knows_password=False):
    success_count = 0
    for _ in range(trials):
        # Alice randomly picks a path
        alice_path = random.choice(['A', 'B'])
        # Bob issues a random challenge
        bob_challenge = random.choice(['A', 'B'])

        if knows_password:
            # Honest prover always succeeds
            success = True
        else:
            # Malicious prover succeeds only if guess matches challenge
            success = (alice_path == bob_challenge)

        if success:
            success_count += 1

    probability = success_count / trials
    print(f"Successful responses: {success_count} / {trials}")
    print(f"Success probability: {probability:.2f}")

# Run 20 trials for a malicious prover
simulate_zkp(trials=20, knows_password=False)

