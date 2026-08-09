"""
Gamification Module

Provides a simple gamification system with points, achievements, and leaderboards
to engage users and encourage participation.
"""

from typing import Dict, List, Optional, Set
from dataclasses import dataclass, field
from datetime import datetime
import json


@dataclass
class Achievement:
    """Represents a user achievement or badge"""
    id: str
    name: str
    description: str
    points: int
    icon: str = "🏆"


@dataclass
class UserProfile:
    """User profile with gamification data"""
    username: str
    points: int = 0
    achievements: Set[str] = field(default_factory=set)
    level: int = 1
    created_at: datetime = field(default_factory=datetime.now)
    last_activity: datetime = field(default_factory=datetime.now)

    def add_points(self, points: int) -> None:
        """Add points and update level"""
        self.points += points
        self.last_activity = datetime.now()
        self._update_level()

    def _update_level(self) -> None:
        """Calculate level based on points (100 points per level)"""
        self.level = (self.points // 100) + 1

    def award_achievement(self, achievement_id: str) -> bool:
        """Award an achievement to the user. Returns True if new."""
        if achievement_id in self.achievements:
            return False
        self.achievements.add(achievement_id)
        return True


class GamificationSystem:
    """Main gamification system managing users, points, and achievements"""

    def __init__(self):
        self.users: Dict[str, UserProfile] = {}
        self.achievements: Dict[str, Achievement] = {}
        self._setup_default_achievements()

    def _setup_default_achievements(self) -> None:
        """Initialize default achievements"""
        default_achievements = [
            Achievement("first_contribution", "First Steps",
                       "Made your first contribution", 10, "🌟"),
            Achievement("issue_creator", "Issue Spotter",
                       "Created 5 issues", 25, "🔍"),
            Achievement("pr_master", "Pull Request Pro",
                       "Opened 10 pull requests", 50, "🚀"),
            Achievement("reviewer", "Code Reviewer",
                       "Reviewed 10 pull requests", 40, "👀"),
            Achievement("century", "Centurion",
                       "Reached 100 points", 100, "💯"),
            Achievement("helpful", "Helpful Hand",
                       "Helped resolve 5 issues", 75, "🤝"),
        ]
        for achievement in default_achievements:
            self.achievements[achievement.id] = achievement

    def register_user(self, username: str) -> UserProfile:
        """Register a new user or return existing profile"""
        if username not in self.users:
            self.users[username] = UserProfile(username=username)
        return self.users[username]

    def award_points(self, username: str, points: int, reason: str = "") -> None:
        """Award points to a user"""
        user = self.register_user(username)
        user.add_points(points)

        # Check for point-based achievements
        if user.points >= 100 and user.award_achievement("century"):
            user.add_points(self.achievements["century"].points)

    def unlock_achievement(self, username: str, achievement_id: str) -> bool:
        """Unlock an achievement for a user"""
        if achievement_id not in self.achievements:
            return False

        user = self.register_user(username)
        if user.award_achievement(achievement_id):
            achievement = self.achievements[achievement_id]
            user.add_points(achievement.points)
            return True
        return False

    def get_leaderboard(self, limit: int = 10) -> List[Dict]:
        """Get top users by points"""
        sorted_users = sorted(
            self.users.values(),
            key=lambda u: (u.points, u.username),
            reverse=True
        )
        return [
            {
                "rank": idx + 1,
                "username": user.username,
                "points": user.points,
                "level": user.level,
                "achievements": len(user.achievements)
            }
            for idx, user in enumerate(sorted_users[:limit])
        ]

    def get_user_stats(self, username: str) -> Optional[Dict]:
        """Get detailed stats for a user"""
        if username not in self.users:
            return None

        user = self.users[username]
        user_achievements = [
            {
                "name": self.achievements[aid].name,
                "description": self.achievements[aid].description,
                "icon": self.achievements[aid].icon
            }
            for aid in user.achievements
            if aid in self.achievements
        ]

        return {
            "username": user.username,
            "points": user.points,
            "level": user.level,
            "achievements": user_achievements,
            "total_achievements": len(user.achievements),
            "created_at": user.created_at.isoformat(),
            "last_activity": user.last_activity.isoformat()
        }

    def export_data(self) -> str:
        """Export gamification data as JSON"""
        data = {
            "users": {
                username: {
                    "points": user.points,
                    "level": user.level,
                    "achievements": list(user.achievements),
                    "created_at": user.created_at.isoformat(),
                    "last_activity": user.last_activity.isoformat()
                }
                for username, user in self.users.items()
            }
        }
        return json.dumps(data, indent=2)


# Example usage
if __name__ == "__main__":
    # Initialize the system
    game = GamificationSystem()

    # Register some users and award points
    game.award_points("alice", 50, "Created an issue")
    game.award_points("bob", 75, "Opened a PR")
    game.award_points("alice", 60, "Reviewed code")

    # Unlock achievements
    game.unlock_achievement("alice", "first_contribution")
    game.unlock_achievement("bob", "pr_master")

    # Display leaderboard
    print("🏆 Leaderboard")
    print("-" * 50)
    for entry in game.get_leaderboard():
        print(f"{entry['rank']}. {entry['username']}: "
              f"{entry['points']} pts (Level {entry['level']}) "
              f"- {entry['achievements']} achievements")

    print("\n📊 User Stats for alice:")
    print("-" * 50)
    stats = game.get_user_stats("alice")
    if stats:
        print(f"Points: {stats['points']}")
        print(f"Level: {stats['level']}")
        print(f"Achievements ({stats['total_achievements']}):")
        for ach in stats['achievements']:
            print(f"  {ach['icon']} {ach['name']}: {ach['description']}")
