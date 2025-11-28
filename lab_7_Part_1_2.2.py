import random
import random

def simulate_malicious(trials=20):
    success_count = 0
    for _ in range(trials):
        # Alice (malicious prover) randomly picks a path
        alice_path = random.choice(['A', 'B'])
        # Bob issues a random challenge
        bob_challenge = random.choice(['A', 'B'])

        # Malicious prover succeeds only if guess matches challenge
        success = (alice_path == bob_challenge)

        if success:
            success_count += 1

    probability = success_count / trials
    print(f"Malicious prover successes: {success_count} / {trials}")
    print(f"Success probability: {probability:.2f}")

# Run 20 trials for a malicious prover
simulate_malicious(trials=20)

