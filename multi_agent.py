import time
import pyttsx3

def run_multi_agent():
    engine = pyttsx3.init()
    
    # Configure voice settings slightly if desired
    voices = engine.getProperty('voices')
    
    agents = [
        {"name": "Agent Alpha (The Optimist)", "voice_index": 0},
        {"name": "Agent Beta (The Pragmatist)", "voice_index": min(1, len(voices)-1)}
    ]
    
    dialogue = [
        ("Alpha", "Hello Beta! I just planned a fantastic 2-day trip to Kuala Terengganu with a waterpark stop!"),
        ("Beta", "Sounds exciting Alpha, but did you check if the waterpark is open and whether traffic on the East Coast Expressway is clear?"),
        ("Alpha", "Of course! Google Maps has all our waypoints ready, from Pasar Payang to the Crystal Mosque and the waterpark."),
        ("Beta", "Excellent. Let's make sure we also pack extra sunscreen and local snacks for the drive. Teamwork makes the dream work!")
    ]
    
    print("=== Multi-Agent Simulation Starting ===")
    for speaker, text in dialogue:
        print(f"[{speaker}]: {text}")
        engine.say(text)
        engine.runAndWait()
        time.sleep(0.5)
    print("=== Simulation Complete ===")

if __name__ == "__main__":
    run_multi_agent()
