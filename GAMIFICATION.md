# Gamification System

A comprehensive gamification system with rewards, achievements, and leaderboards to increase user engagement.

## Features

### 🎯 Points System
- Award points for user activities (issues, PRs, reviews, etc.)
- Automatic level progression (100 points per level)
- Track user activity over time

### 🏆 Achievements
- Pre-defined achievements for common milestones
- Customizable achievement system
- Automatic point bonuses on unlock

### 📊 Leaderboard
- Real-time ranking based on points
- Top user tracking
- Displays level and achievement count

## Quick Start

```python
from gamification import GamificationSystem

# Initialize the system
game = GamificationSystem()

# Award points for user actions
game.award_points("username", 25, "Opened a pull request")
game.award_points("username", 10, "Reviewed code")

# Unlock achievements
game.unlock_achievement("username", "first_contribution")

# Get leaderboard
leaderboard = game.get_leaderboard(limit=10)
for entry in leaderboard:
    print(f"{entry['rank']}. {entry['username']}: {entry['points']} points")

# Get user statistics
stats = game.get_user_stats("username")
print(f"Level: {stats['level']}, Points: {stats['points']}")
```

## Default Achievements

| Achievement | Description | Points | Icon |
|------------|-------------|--------|------|
| First Steps | Made your first contribution | 10 | 🌟 |
| Issue Spotter | Created 5 issues | 25 | 🔍 |
| Pull Request Pro | Opened 10 pull requests | 50 | 🚀 |
| Code Reviewer | Reviewed 10 pull requests | 40 | 👀 |
| Centurion | Reached 100 points | 100 | 💯 |
| Helpful Hand | Helped resolve 5 issues | 75 | 🤝 |

## Integration Examples

### GitHub Actions Integration

```yaml
- name: Award Points
  run: |
    python -c "
    from gamification import GamificationSystem
    game = GamificationSystem()
    game.award_points('${{ github.actor }}', 25, 'Created PR')
    print(game.get_user_stats('${{ github.actor }}'))
    "
```

### Web API Integration

```python
from gamification import GamificationSystem
from flask import Flask, jsonify

app = Flask(__name__)
game = GamificationSystem()

@app.route('/leaderboard')
def leaderboard():
    return jsonify(game.get_leaderboard())

@app.route('/user/<username>')
def user_stats(username):
    return jsonify(game.get_user_stats(username))
```

## Point Awards Guide

Recommended point values for different activities:

- **Issue Created**: 10 points
- **Pull Request Opened**: 25 points
- **Pull Request Merged**: 50 points
- **Code Review**: 15 points
- **Bug Fix**: 30 points
- **Documentation**: 20 points
- **Helping Others**: 10 points

## Customization

### Adding Custom Achievements

```python
from gamification import Achievement

# Create custom achievement
custom = Achievement(
    id="speedrun",
    name="Speed Runner",
    description="Merged 3 PRs in one day",
    points=75,
    icon="⚡"
)

# Add to system
game.achievements[custom.id] = custom
```

### Adjusting Level Progression

Modify the `_update_level()` method in `UserProfile` class to change the points-per-level calculation.

## Data Persistence

Export and save gamification data:

```python
# Export to JSON
data = game.export_data()

# Save to file
with open('gamification_data.json', 'w') as f:
    f.write(data)
```

## Best Practices

1. **Balance Points**: Keep point values balanced to maintain fairness
2. **Regular Updates**: Update leaderboard regularly to keep users engaged
3. **Meaningful Achievements**: Create achievements that encourage desired behaviors
4. **Public Display**: Show leaderboards prominently to drive competition
5. **Fair Play**: Implement safeguards against gaming the system

## License

This gamification system is provided as-is for integration into your projects.
