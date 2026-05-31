import votekit as vk
from votekit import Ballot, PreferenceProfile
from votekit.elections import STV


def run_nomnom_simulation():
    print("=" * 60)
    print("INITIALIZING NOMNOM TOWN ELECTIONS ENGINE (VOTEKIT)")
    print("=" * 60)

    # 1. Define the Candidate Pool matching the Scenario 4 parameters
    candidates = ["V1", "V2", "C1", "C2", "CC", "M", "BM"]

    # 2. Replicate the Exact 100-Voter Ballot Preference Matrix
    # Syntax: Ballot(ranking=[(...), (...), ...], weight=count)
    ballots = [
        Ballot(ranking=[("V1",), ("V2",)], weight=40),
        Ballot(ranking=[("C1",), ("C2",)], weight=35),
        Ballot(ranking=[("CC",), ("C1",), ("C2",)], weight=15),
        Ballot(ranking=[("M",), ("C1",), ("C2",)], weight=7),
        Ballot(ranking=[("BM",), ("V1",), ("V2",)], weight=3)
    ]

    # 3. Compile ballots into a unified VoteKit Preference Profile
    profile = PreferenceProfile(ballots=ballots, candidates=candidates)

    # 4. Configure and Execute the Multi-Winner STV Election Pipeline
    # Instantiating the class runs the election engine automatically in modern VoteKit
    election = STV(profile=profile, n_seats=3)

    # 5. Programmatically Output the Verified Winners using official getter methods
    print("\n" + "-" * 40)
    print("ELECTION STATE COMPLETE: SEATS ASSIGNED")
    print("-" * 40)
    print(f"Elected Candidates Vector: {election.get_elected()}")
    print(f"Eliminated Candidates Vector: {election.get_eliminated()}")
    print("-" * 40)

    # 6. Print Round-by-Round Log Data to Verify Cascade Logic
    for round_num, state in enumerate(election.election_states):
        print(f"\n[ROUND {round_num}] Remaining Pool: {state.remaining}")
        print(f"Newly Elected This Round: {state.elected}")
        print(f"Eliminated This Round: {state.eliminated}")
        print(f"Current Tally Array: {state.scores}")


if __name__ == "__main__":
    run_nomnom_simulation()