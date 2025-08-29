#!/usr/bin/env python3
"""
TinderGlowUp Setup Script
Quick setup for first-time users
"""

import os
import sys

def main():
    print("🔥 TinderGlowUp Setup")
    print("=" * 25)
    
    # Check Python version
    if sys.version_info < (3, 8):
        print("❌ Python 3.8+ required. You have:", sys.version)
        return False
    
    print("✅ Python version check passed")
    
    # Check if .env exists
    if not os.path.exists('.env'):
        if os.path.exists('env.example'):
            print("📝 Creating .env file from template...")
            with open('env.example', 'r') as f:
                content = f.read()
            with open('.env', 'w') as f:
                f.write(content)
            print("✅ .env file created!")
            print("🚨 IMPORTANT: Edit .env and add your GEMINI_API_KEY")
        else:
            print("❌ env.example not found")
            return False
    else:
        print("✅ .env file already exists")
    
    # Check/create my_photos directory
    if not os.path.exists('my_photos'):
        os.makedirs('my_photos')
        print("✅ Created my_photos directory")
    else:
        print("✅ my_photos directory exists")
    
    # Check for photos
    photo_extensions = ['.jpg', '.jpeg', '.png', '.webp']
    photos = []
    for ext in photo_extensions:
        photos.extend([f for f in os.listdir('my_photos') if f.lower().endswith(ext)])
    
    if photos:
        print(f"✅ Found {len(photos)} photo(s) in my_photos/")
    else:
        print("📸 No photos found in my_photos/")
        print("   Add your photos there to get started!")
    
    print("\n🚀 Setup Complete!")
    print("\nNext steps:")
    print("1. Get API key: https://ai.google.dev/gemini-api/docs/get-started/tutorial")
    print("2. Edit .env file and add your GEMINI_API_KEY")
    print("3. Add photos to my_photos/ folder")
    print("4. Run: python tinderglowup.py")
    
    return True

if __name__ == "__main__":
    main()
