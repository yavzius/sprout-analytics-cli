# Contributing to Sprout Analytics CLI

Thank you for your interest in contributing to Sprout Analytics CLI! We welcome contributions from the community and are pleased to have you participate.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How to Contribute](#how-to-contribute)
- [Development Guidelines](#development-guidelines)
- [Testing](#testing)
- [Submitting Changes](#submitting-changes)
- [Reporting Issues](#reporting-issues)

## 🤝 Code of Conduct

This project and everyone participating in it is governed by our commitment to creating a welcoming and inclusive environment. By participating, you are expected to uphold high standards of respectful communication and collaboration.

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic familiarity with social media analytics concepts

### Development Setup

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/yavzius/sprout-analytics-cli.git
   cd sprout-analytics-cli
   ```
3. **Set up the development environment**:
   ```bash
   ./install.sh
   pip install -r requirements.txt
   ```
4. **Create a new branch** for your feature:
   ```bash
   git checkout -b feature/your-feature-name
   ```

### Project Structure

```
sprout-analytics-cli/
├── analyze                    # Main CLI tool
├── modules/                   # Platform analysis modules
│   ├── instagram_analysis.py
│   ├── linkedin_analysis.py
│   ├── tiktok_analysis.py
│   └── youtube_analysis.py
├── data/                     # CSV data files (gitignored)
├── output/                   # Generated reports
├── tests/                    # Test files (future)
└── docs/                     # Documentation (future)
```

## 🛠 How to Contribute

### Types of Contributions

We welcome several types of contributions:

- **Bug fixes**: Fix issues with existing functionality
- **New platform analyzers**: Add support for additional social media platforms
- **Feature enhancements**: Improve existing analysis capabilities
- **Documentation**: Improve README, code comments, or add examples
- **Performance optimizations**: Make the tool faster or more efficient
- **Testing**: Add test coverage for existing functionality

### Priority Areas

Current areas where we especially welcome contributions:

1. **Additional Platform Support**: Pinterest, Snapchat, Discord, etc.
2. **Enhanced Analytics**: More sophisticated metrics and insights
3. **Data Visualization**: Charts and graphs in output reports
4. **Testing Framework**: Unit and integration tests
5. **Performance Optimization**: Speed improvements for large datasets

## 💻 Development Guidelines

### Code Style

- **Python Style**: Follow PEP 8 conventions
- **Function Documentation**: Include docstrings for all functions
- **Variable Names**: Use descriptive, clear variable names
- **Comments**: Add comments for complex logic

### Example Code Style

```python
def analyze_platform(data: pd.DataFrame, platform: str) -> Dict:
    """
    Analyze performance data for a specific platform.
    
    Args:
        data (pd.DataFrame): Filtered platform data
        platform (str): Platform name (e.g., 'Instagram', 'LinkedIn')
    
    Returns:
        Dict: Analysis results with metrics and insights
    """
    if data.empty:
        return {
            'summary': {'posts': 0, 'total_engagement': 0, 'avg_engagement': 0},
            'insights': [],
            'recommendations': []
        }
    
    # Clean data to avoid pandas warnings
    data = data.copy()
    data['Engagements'] = data['Engagements'].apply(clean_numeric)
    
    # Calculate metrics
    total_engagement = int(data['Engagements'].sum())
    avg_engagement = round(float(data['Engagements'].mean()), 1)
    
    return {
        'summary': {
            'posts': len(data),
            'total_engagement': total_engagement,
            'avg_engagement': avg_engagement
        }
    }
```

### Adding New Platform Analyzers

To add a new social media platform:

1. **Create a new module**: `modules/newplatform_analysis.py`
2. **Follow the existing pattern**: Use other platform analyzers as templates
3. **Include comprehensive metrics**: Platform-specific insights and recommendations
4. **Test with real data**: Ensure it works with actual CSV exports

### Platform Analyzer Template

```python
def analyze_newplatform(data):
    """Analyze NewPlatform performance data."""
    
    if data.empty:
        return {
            'summary': {'posts': 0, 'total_engagement': 0, 'avg_engagement': 0},
            'insights': [],
            'recommendations': []
        }
    
    # Clean data
    data = data.copy()
    for col in ['Engagements', 'Views', 'Likes', 'Comments']:
        if col in data.columns:
            data[col] = data[col].apply(clean_numeric)
    
    # Platform-specific analysis logic here
    
    return {
        'summary': {
            # Basic metrics
        },
        'content_analysis': {
            # Content performance insights
        },
        'timing_insights': {
            # Optimal posting times
        },
        'recommendations': [
            # Actionable recommendations
        ]
    }
```

## 🧪 Testing

### Manual Testing

Test your changes with sample data:

```bash
# Test basic functionality
./analyze --period "2024-09-01,2024-09-08" --event "Test Analysis"

# Test with data export
./analyze --period "2024-09-01,2024-09-08" --export-data

# Test AI integration (requires API key)
./analyze --period "2024-09-01,2024-09-08" --ai
```

### Test Data

- Use anonymized or synthetic data for testing
- Ensure your changes work with various CSV formats
- Test edge cases (empty data, missing columns, etc.)

## 📤 Submitting Changes

### Pull Request Process

1. **Ensure your changes work**: Test thoroughly with various scenarios
2. **Update documentation**: Update README if you've added new features
3. **Write clear commit messages**: 
   ```
   Add Instagram Reels analysis support
   
   - Added Reels-specific metrics tracking
   - Enhanced content type detection
   - Updated insights for video content
   ```
4. **Create a pull request**: 
   - Use a clear, descriptive title
   - Explain what your changes do
   - Reference any related issues

### Pull Request Template

```markdown
## Description
Brief description of the changes made.

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Performance improvement
- [ ] Documentation update
- [ ] Other (please describe)

## Testing
- [ ] Tested with sample data
- [ ] Verified all platforms still work
- [ ] Checked output format is correct

## Additional Notes
Any additional information about the changes.
```

## 🐛 Reporting Issues

### Before Submitting an Issue

1. **Check existing issues**: Make sure the issue hasn't been reported already
2. **Try the latest version**: Ensure you're using the most recent code
3. **Gather information**: Collect relevant details about the problem

### Issue Template

When reporting bugs, please include:

- **Description**: Clear description of the issue
- **Steps to Reproduce**: Exact steps that trigger the problem
- **Expected Behavior**: What you expected to happen
- **Actual Behavior**: What actually happened
- **Environment**: Python version, OS, CSV format details
- **Sample Data**: Anonymized sample data if relevant

### Example Issue

```markdown
## Bug Report: Analysis fails with missing 'Likes' column

**Description**: The Instagram analyzer crashes when the CSV doesn't include a 'Likes' column.

**Steps to Reproduce**:
1. Export CSV from Sprout Social without 'Likes' column
2. Run `./analyze --period "2024-09-01,2024-09-08"`
3. Error occurs during Instagram analysis

**Expected**: Analysis should continue with available columns
**Actual**: KeyError: 'Likes'

**Environment**: Python 3.9, macOS, Sprout Social CSV export
```

## 🎯 Feature Requests

We welcome feature requests! Please:

1. **Search existing requests** first
2. **Describe the use case** clearly
3. **Explain the business value** 
4. **Provide examples** if possible

## 📚 Resources

- [Python PEP 8 Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Pandas Documentation](https://pandas.pydata.org/docs/)
- [Social Media Analytics Best Practices](https://sproutsocial.com/insights/social-media-analytics/)

## 🆘 Getting Help

- **GitHub Discussions**: For general questions and ideas
- **GitHub Issues**: For bugs and specific problems
- **Code Review**: Don't hesitate to ask for feedback on your contributions

## 🙏 Recognition

Contributors will be recognized in our README and release notes. We appreciate every contribution, from bug fixes to major features!

---

Thank you for contributing to Sprout Analytics CLI! Your contributions help make social media analytics more accessible and powerful for everyone.
