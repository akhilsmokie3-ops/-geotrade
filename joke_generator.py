import requests
import json
from typing import Dict, Optional

class JokeGenerator:
    """A random joke generator using external APIs."""
    
    def __init__(self):
        """Initialize the joke generator with available API endpoints."""
        self.apis = {
            'jokeapi': 'https://v2.jokeapi.dev/joke/Any?format=json',
            'official': 'https://official-joke-api.appspot.com/random_joke',
            'dad': 'https://icanhazdadjoke.com/?format=json'
        }
    
    def get_joke_from_jokeapi(self) -> Optional[Dict]:
        """
        Fetch a joke from JokeAPI.
        Returns a dictionary with joke content or None if failed.
        """
        try:
            response = requests.get(self.apis['jokeapi'], timeout=5)
            response.raise_for_status()
            data = response.json()
            
            if data.get('type') == 'single':
                return {
                    'source': 'JokeAPI',
                    'joke': data.get('joke'),
                    'category': data.get('category')
                }
            else:
                return {
                    'source': 'JokeAPI',
                    'joke': f"{data.get('setup')} {data.get('delivery')}",
                    'category': data.get('category')
                }
        except requests.RequestException as e:
            print(f"Error fetching from JokeAPI: {e}")
            return None
    
    def get_joke_from_official(self) -> Optional[Dict]:
        """
        Fetch a joke from Official Joke API.
        Returns a dictionary with joke content or None if failed.
        """
        try:
            response = requests.get(self.apis['official'], timeout=5)
            response.raise_for_status()
            data = response.json()
            
            return {
                'source': 'Official Joke API',
                'joke': f"{data.get('setup')} {data.get('punchline')}",
                'type': data.get('type')
            }
        except requests.RequestException as e:
            print(f"Error fetching from Official Joke API: {e}")
            return None
    
    def get_dad_joke(self) -> Optional[Dict]:
        """
        Fetch a dad joke from icanhazdadjoke.com.
        Returns a dictionary with joke content or None if failed.
        """
        try:
            response = requests.get(self.apis['dad'], timeout=5)
            response.raise_for_status()
            data = response.json()
            
            return {
                'source': 'icanhazdadjoke',
                'joke': data.get('joke'),
                'rating': data.get('score', 'N/A')
            }
        except requests.RequestException as e:
            print(f"Error fetching dad joke: {e}")
            return None
    
    def get_random_joke(self) -> Optional[Dict]:
        """
        Get a random joke from one of the available APIs.
        Returns a dictionary with joke content or None if all APIs fail.
        """
        import random
        
        api_methods = [
            self.get_joke_from_jokeapi,
            self.get_joke_from_official,
            self.get_dad_joke
        ]
        
        # Shuffle to randomly pick an API
        random.shuffle(api_methods)
        
        for method in api_methods:
            joke = method()
            if joke:
                return joke
        
        return None


def main():
    """Main function to demonstrate the joke generator."""
    generator = JokeGenerator()
    
    print("🎭 Random Joke Generator 🎭")
    print("=" * 50)
    
    for i in range(3):
        print(f"\nJoke #{i + 1}:")
        print("-" * 50)
        
        joke = generator.get_random_joke()
        
        if joke:
            print(f"Source: {joke.get('source')}")
            print(f"Joke: {joke.get('joke')}")
            if joke.get('category'):
                print(f"Category: {joke.get('category')}")
            print()
        else:
            print("Failed to fetch joke. Please try again later.")
    
    print("=" * 50)


if __name__ == "__main__":
    main()
