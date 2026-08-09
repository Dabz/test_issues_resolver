#!/usr/bin/env python3
"""
Example demonstrating the gamification system in action.

This script simulates user activities and shows how the gamification
system tracks points, achievements, and leaderboards.
"""

from gamification import GamificationSystem


def main():
    print("=" * 60)
    print("  Gamification System Demo")
    print("=" * 60)
    print()

    # Initialize the gamification system
    game = GamificationSystem()

    # Simulate various user activities
    print("📝 Simulating user activities...")
    print()

    activities = [
        ("alice", 10, "Created first issue"),
        ("bob", 25, "Opened a pull request"),
        ("charlie", 15, "Reviewed pull request"),
        ("alice", 25, "Opened a pull request"),
        ("bob", 50, "Pull request merged"),
        ("alice", 20, "Added documentation"),
        ("charlie", 30, "Fixed a bug"),
        ("alice", 25, "Opened another PR"),
        ("bob", 15, "Code review"),
        ("charlie", 25, "Opened PR"),
    ]

    for username, points, action in activities:
        game.award_points(username, points, action)
        print(f"  ✓ {username}: +{points} pts for '{action}'")

    print()
    print("🏆 Unlocking achievements...")
    print()

    # Unlock some achievements
    achievements_to_unlock = [
        ("alice", "first_contribution"),
        ("bob", "first_contribution"),
        ("charlie", "first_contribution"),
        ("alice", "pr_master"),
    ]

    for username, achievement_id in achievements_to_unlock:
        if game.unlock_achievement(username, achievement_id):
            ach = game.achievements[achievement_id]
            print(f"  {ach.icon} {username} unlocked '{ach.name}' "
                  f"(+{ach.points} bonus points)")

    print()
    print("=" * 60)
    print("  LEADERBOARD")
    print("=" * 60)
    print()

    leaderboard = game.get_leaderboard()
    for entry in leaderboard:
        stars = "⭐" * min(entry['level'], 5)
        print(f"  #{entry['rank']} {entry['username']:<12} "
              f"{entry['points']:>4} pts {stars} "
              f"Level {entry['level']} "
              f"({entry['achievements']} achievements)")

    print()
    print("=" * 60)
    print("  USER PROFILE: alice")
    print("=" * 60)
    print()

    stats = game.get_user_stats("alice")
    if stats:
        print(f"  Username: {stats['username']}")
        print(f"  Points: {stats['points']}")
        print(f"  Level: {stats['level']}")
        print(f"  Total Achievements: {stats['total_achievements']}")
        print()
        print("  Unlocked Achievements:")
        for ach in stats['achievements']:
            print(f"    {ach['icon']} {ach['name']}")
            print(f"       {ach['description']}")

    print()
    print("=" * 60)
    print("✅ Demo complete!")
    print("=" * 60)


if __name__ == "__main__":
    main()
