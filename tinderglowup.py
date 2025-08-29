#!/usr/bin/env python3
"""
TinderGlowUp - AI Photo Editor for Dating Profiles
Uses Google's Gemini 2.5 Flash Image model to edit and enhance your existing photos
for irresistible Tinder profiles - change backgrounds, lighting, settings, and more!
"""

import os
import glob
import base64
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Configuration
PHOTOS_FOLDER = "my_photos"  # Folder where user places their photos
SUPPORTED_FORMATS = ['.jpg', '.jpeg', '.png', '.webp']

def setup_photos_folder():
    """Create photos folder if it doesn't exist and provide instructions."""
    if not os.path.exists(PHOTOS_FOLDER):
        os.makedirs(PHOTOS_FOLDER)
        print(f"📁 Created '{PHOTOS_FOLDER}' folder for your photos.")
        print(f"Please add your photos to the '{PHOTOS_FOLDER}' folder and restart the app.")
        return False
    return True

def load_user_photos():
    """Load all supported images from the photos folder."""
    if not os.path.exists(PHOTOS_FOLDER):
        return []
    
    photos = []
    for ext in SUPPORTED_FORMATS:
        pattern = os.path.join(PHOTOS_FOLDER, f"*{ext}")
        photos.extend(glob.glob(pattern, recursive=False))
        pattern = os.path.join(PHOTOS_FOLDER, f"*{ext.upper()}")
        photos.extend(glob.glob(pattern, recursive=False))
    
    return sorted(photos)

def encode_image_to_base64(image_path):
    """Convert image to base64 for API."""
    with open(image_path, "rb") as image_file:
        return base64.b64encode(image_file.read()).decode('utf-8')

def get_editing_options():
    """Get popular photo editing options for Tinder profiles."""
    return [
        "Change background to professional office setting with natural lighting",
        "Replace background with beautiful outdoor scenery (mountains, beach, city)",
        "Improve lighting and add warm, golden hour glow",
        "Change setting to trendy coffee shop or restaurant",
        "Add sophisticated library or bookstore background",
        "Replace background with travel destination (Paris, NYC, tropical beach)",
        "Enhance photo with better lighting and remove distractions",
        "Change to gym or fitness studio background (tasteful, not mirror selfie)",
        "Add artistic background like art gallery or creative studio",
        "Improve overall photo quality, colors, and professional appearance"
    ]

def edit_tinder_photo(prompt: str, output_filename: str = "edited_tinder.png", conversation_history: list = None, user_photos: list = None):
    """
    Edit and enhance a Tinder photo using the NanoBanana model.
    
    Args:
        prompt (str): Text description of how to edit the photo
        output_filename (str): Name of the output image file
        conversation_history (list): Previous conversation messages for context
        user_photos (list): List of user photo paths to edit
    
    Returns:
        str: The model's text response (if any)
    """
    
    # Initialize the Gemini client
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError("GEMINI_API_KEY not found in environment variables. Please set it in your .env file.")
    
    # Configure the client with API key
    client = genai.Client(api_key=api_key)
    
    print(f"Editing your photo: '{prompt}'")
    print("This may take a few seconds...")
    
    # Prepare conversation contents
    if conversation_history is None:
        conversation_history = []
    
    # Prepare contents list
    contents = conversation_history.copy()
    
    # Add user photos for editing if available
    if user_photos:
        print(f"Editing photo: {os.path.basename(user_photos[0])}")
        # Add the photo to edit (using the first one for now)
        try:
            with open(user_photos[0], 'rb') as f:
                image_data = f.read()
            contents.append({
                "role": "user", 
                "parts": [
                    {"text": f"Please edit this photo of me for my Tinder profile. Keep my face and appearance exactly the same, but: {prompt}. Make sure I look attractive and the photo is high quality for dating apps."},
                    {"inline_data": {"mime_type": "image/jpeg", "data": base64.b64encode(image_data).decode()}}
                ]
            })
        except Exception as e:
            print(f"Warning: Could not load photo to edit: {e}")
            contents.append(prompt)
    else:
        contents.append(f"Please create an edited photo for Tinder: {prompt}")
    
    try:
        # Generate content using the NanoBanana model
        response = client.models.generate_content(
            model="gemini-2.5-flash-image-preview",
            contents=contents,
        )
        
        # Process the response
        model_response = None
        image_generated = False
        for part in response.candidates[0].content.parts:
            if part.text is not None:
                model_response = part.text
                print(f"🎨 Photo Editor: {part.text}")
            elif part.inline_data is not None:
                # Save the edited image
                image = Image.open(BytesIO(part.inline_data.data))
                image.save(output_filename)
                print(f"✨ Photo edited and saved: '{output_filename}'")
                image_generated = True
                
                # Display image info
                print(f"Ready for Tinder! Size: {image.size[0]}×{image.size[1]} pixels")
        
        return model_response
                
    except Exception as e:
        print(f"❌ Error generating image: {str(e)}")
        raise

def get_edited_filename(prompt: str, counter: int) -> str:
    """Generate a safe filename for edited Tinder photos."""
    # Take first few words and clean them
    words = prompt.lower().split()[:3]
    safe_words = []
    for word in words:
        # Keep only alphanumeric characters
        safe_word = ''.join(c for c in word if c.isalnum())
        if safe_word:
            safe_words.append(safe_word)
    
    if safe_words:
        base_name = "_".join(safe_words)
    else:
        base_name = "edited_photo"
    
    return f"edited_{base_name}_{counter:03d}.png"

def print_help():
    """Print help information for Tinder photo editor."""
    print("\n📋 Available Commands:")
    print("  • Describe edits: 'Change background to beach', 'Improve lighting'")
    print("  • 'options' - Show popular editing options")
    print("  • 'help' or '?' - Show this help message")
    print("  • 'history' - Show editing history")
    print("  • 'clear' - Clear editing history")
    print("  • 'quit', 'exit', or 'q' - Exit the program")
    print("  • Press Ctrl+C to exit at any time")
    print("\n🎨 Photo Editing Focus:")
    print("  • Background changes: 'Replace background with coffee shop'")
    print("  • Lighting improvements: 'Add warm golden hour lighting'")
    print("  • Setting changes: 'Change to professional office setting'")
    print("  • Quality enhancements: 'Improve photo quality and remove distractions'")
    print("  • Keep requesting edits: 'Make the background more blurred'\n")

def print_editing_options():
    """Print popular photo editing options."""
    options = get_editing_options()
    print("\n🎨 Popular Photo Editing Options:")
    print("=" * 50)
    for i, option in enumerate(options, 1):
        print(f"{i:2d}. {option}")
    print("=" * 50)
    print("💬 Just type the number (e.g., '3') or describe your own edit!\n")

def print_history(conversation_history):
    """Print the conversation history."""
    if not conversation_history:
        print("\n📝 No editing history yet. Start editing your photos!\n")
        return
    
    print("\n📝 Photo Editing History:")
    print("-" * 30)
    for i, msg in enumerate(conversation_history, 1):
        if isinstance(msg, str):
            print(f"{i}. You: {msg}")
        else:
            print(f"{i}. {msg}")
    print("-" * 30 + "\n")

def main():
    """Main function for Tinder photo editor."""
    
    print("🔥 TinderGlowUp - AI Photo Editor")
    print("=" * 35)
    print("Transform your photos for irresistible dating profiles!")
    print("Type 'help' for commands or 'options' for editing ideas.\n")
    
    # Check API key first
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("❌ GEMINI_API_KEY not found in environment variables.")
        print("Please set it in your .env file and try again.")
        return
    
    # Setup and check photos folder
    if not setup_photos_folder():
        return
    
    # Load user photos
    user_photos = load_user_photos()
    if not user_photos:
        print(f"📸 No photos found in '{PHOTOS_FOLDER}' folder!")
        print("Please add your photos (.jpg, .jpeg, .png, .webp) to this folder and restart.")
        print("These photos will be edited and enhanced for your Tinder profile.\n")
        return
    
    print(f"✅ Found {len(user_photos)} photo(s) to edit:")
    for i, photo in enumerate(user_photos, 1):
        print(f"   {i}. {os.path.basename(photo)}")
    print("📝 I'll edit the first photo by default. You can ask me to edit specific ones later.\n")
    
    image_counter = 1
    conversation_history = []
    
    try:
        while True:
            try:
                # Get user input
                prompt = input("🎨 How should I edit your photo? ").strip()
                
                # Handle empty input
                if not prompt:
                    print("Please describe how you want me to edit your photo.\n")
                    continue
                
                # Handle commands
                if prompt.lower() in ['quit', 'exit', 'q']:
                    print("\n🔥 Thanks for using TinderGlowUp! Your photos look amazing!")
                    break
                elif prompt.lower() in ['help', '?']:
                    print_help()
                    continue
                elif prompt.lower() == 'options':
                    print_editing_options()
                    continue
                elif prompt.lower() == 'history':
                    print_history(conversation_history)
                    continue
                elif prompt.lower() == 'clear':
                    conversation_history.clear()
                    print("🧹 Editing history cleared!\n")
                    continue
                
                # Handle numbered option selection
                options = get_editing_options()
                if prompt.isdigit():
                    option_num = int(prompt)
                    if 1 <= option_num <= len(options):
                        prompt = options[option_num - 1]
                        print(f"🎨 Editing: {prompt}")
                    else:
                        print(f"❌ Please choose a number between 1 and {len(options)}")
                        continue
                
                # Generate filename
                output_filename = get_edited_filename(prompt, image_counter)
                
                print(f"\n🎨 Editing your photo now...")
                
                # Edit the Tinder photo
                model_response = edit_tinder_photo(prompt, output_filename, conversation_history, user_photos)
                
                # Add user prompt to conversation history
                conversation_history.append(prompt)
                
                # Add model response to conversation history if available
                if model_response:
                    conversation_history.append(f"Photo Editor: {model_response}")
                
                image_counter += 1
                print("🔥 Photo ready for Tinder!")
                print("-" * 40)
                
            except KeyboardInterrupt:
                print("\n\n🔥 Thanks for using TinderGlowUp! Your photos look amazing!")
                break
            except EOFError:
                print("\n\n🔥 Thanks for using TinderGlowUp! Your photos look amazing!")
                break
            except Exception as e:
                print(f"\n❌ Error: {str(e)}")
                print("Let's try editing your photo differently!\n")
                
    except Exception as e:
        print(f"\n❌ Failed to start TinderGlowUp: {str(e)}")
        print("\nPlease make sure:")
        print("1. You have set your GEMINI_API_KEY in the .env file")
        print("2. You have installed the required dependencies: pip install -r requirements.txt")
        print("3. Your API key has access to the Gemini 2.5 Flash Image model")
        print("4. You have photos in the 'my_photos' folder to edit")

if __name__ == "__main__":
    main()
