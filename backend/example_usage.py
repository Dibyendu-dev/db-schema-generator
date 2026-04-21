"""
Example usage of the schema generator
"""

import requests
import json

BASE_URL = "http://localhost:8000"


def generate_schema(user_input: str) -> dict:
    """Generate a schema from user input"""
    response = requests.post(
        f"{BASE_URL}/run",
        json={"input": user_input},
        headers={"Content-Type": "application/json"},
    )

    if response.status_code == 200:
        return response.json()
    else:
        print(f"Error: {response.status_code}")
        print(response.text)
        return None


def health_check() -> bool:
    """Check if the API is running"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        return response.status_code == 200
    except:
        return False


if __name__ == "__main__":
    # Check if API is running
    if not health_check():
        print("❌ API is not running. Start it with: python main.py")
        exit(1)

    print("✅ API is healthy\n")

    # Example 1: E-commerce platform
    print("=" * 60)
    print("Example 1: E-commerce Platform")
    print("=" * 60)

    user_input = """
    An e-commerce platform with the following requirements:
    - Users with profiles and authentication
    - Products with categories and inventory
    - Shopping cart and orders
    - Payment processing
    - Reviews and ratings
    """

    result = generate_schema(user_input)
    if result:
        print("\n📊 Generated Schema:")
        print(result["schema"])
        print(f"\n📝 Feedback:\n{result['feedback']}")
        print(f"\n⭐ Score: {result['score']}/10")

    # Example 2: Social media platform
    print("\n" + "=" * 60)
    print("Example 2: Social Media Platform")
    print("=" * 60)

    user_input = """
    A social media platform with:
    - User profiles and authentication
    - Posts and comments
    - Likes and follows
    - Direct messaging
    - Hashtags and trending
    """

    result = generate_schema(user_input)
    if result:
        print("\n📊 Generated Schema:")
        print(result["schema"])
        print(f"\n📝 Feedback:\n{result['feedback']}")
        print(f"\n⭐ Score: {result['score']}/10")
