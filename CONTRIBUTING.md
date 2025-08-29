# Contributing to TinderGlowUp 🤝

Thank you for your interest in contributing to TinderGlowUp! We welcome contributions from the community.

## 🚀 Ways to Contribute

### 🐛 Bug Reports
- Use the GitHub issue tracker
- Include steps to reproduce
- Provide your environment details
- Share example photos (if comfortable)

### 💡 Feature Requests
- Suggest new editing options
- Propose UI improvements
- Request new photo scenarios
- Share dating app trends

### 🔧 Code Contributions
- Fork the repository
- Create a feature branch
- Follow Python best practices
- Add tests if applicable
- Submit a pull request

## 🛠️ Development Setup

1. **Fork & Clone**
```bash
git clone https://github.com/yourusername/TinderGlowUp.git
cd TinderGlowUp
```

2. **Install Dependencies**
```bash
pip install -r requirements.txt
```

3. **Set up Environment**
```bash
cp env.example .env
# Add your GEMINI_API_KEY to .env
```

4. **Test Your Changes**
```bash
python tinderglowup.py
```

## 📋 Coding Guidelines

- **Python Style**: Follow PEP 8
- **Comments**: Document complex logic
- **Error Handling**: Graceful failure recovery
- **User Experience**: Keep the interface simple
- **Privacy**: Never log or store user photos

## 🎯 Priority Areas

1. **New Editing Options**: More background scenarios
2. **Better Error Messages**: User-friendly feedback
3. **Performance**: Faster processing
4. **Documentation**: Setup tutorials
5. **Testing**: Automated testing suite

## 📝 Pull Request Process

1. **Description**: Clearly explain your changes
2. **Testing**: Verify your changes work
3. **Documentation**: Update README if needed
4. **Code Review**: Respond to feedback promptly

## 🎨 Adding New Editing Scenarios

To add new background options:

1. Edit `get_editing_options()` in `tinderglowup.py`
2. Add descriptive, dating-focused prompts
3. Test with various photo types
4. Update documentation

Example:
```python
def get_editing_options():
    return [
        # ... existing options ...
        "Your new amazing scenario description",
    ]
```

## 🔐 Privacy Guidelines

- **No Data Collection**: Don't track user behavior
- **Secure Processing**: Only use official APIs
- **Local First**: Keep processing local when possible
- **Transparency**: Be clear about data usage

## 🏆 Recognition

Contributors will be:
- Listed in the README
- Credited in release notes
- Given GitHub contributor status

## 📞 Questions?

- Open a GitHub issue
- Start a discussion
- Check existing documentation

Thanks for helping make dating profile photos better for everyone! 💕
