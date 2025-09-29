#!/bin/bash
# Sprout Analytics CLI - Quick Setup Script

echo "Sprout Analytics CLI - Setup"
echo "============================="

# Install Python dependencies
echo "Installing Python dependencies..."
pip install pandas numpy matplotlib seaborn openai --quiet

# Create necessary directories
echo "Creating directory structure..."
mkdir -p data output examples

# Set permissions
chmod +x analyze

echo ""
echo "Setup complete!"
echo ""
echo "Next steps:"
echo "1. Place your Sprout Social CSV export at: data/post_level_performance.csv"
echo "2. Run analysis: ./analyze --period 'YYYY-MM-DD,YYYY-MM-DD' --event 'Event Name'"
echo "3. For AI insights: ./analyze --period 'YYYY-MM-DD,YYYY-MM-DD' --event 'Event Name' --ai"
echo ""
echo "Optional: Set OPENAI_API_KEY environment variable for AI insights"
