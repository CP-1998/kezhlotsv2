import json
import os

class Registry:
    def __init__(self):
        self.lib = {}
        
    def load_content(self):
        print("--- Loading Content Modules ---")
        content_dir = "contentlibs"
        
        # Ensure directory exists
        if not os.path.exists(content_dir):
            os.makedirs(content_dir)
            print(f"Created {content_dir} directory.")
            return

        for filename in os.listdir(content_dir):
            if filename.endswith(".JSON"):
                category = filename.replace(".JSON", "").lower()
                filepath = os.path.join(content_dir, filename)
                
                try:
                    with open(filepath, 'r') as f:
                        data = json.load(f)
                        self.lib[category] = data
                        print(f"Loaded module: {category}")
                except Exception as e:
                    print(f"Failed to load {filename}: {e}")
                    
    def get(self, category, key=None):
        if category not in self.lib:
            print(f"Warning: Category '{category}' not found.")
            return None
            
        if key:
            # Handle nested keys if needed, but for now simple lookup
            # Some JSONs have sub-keys (e.g. Names -> Cultures -> Kezhlot)
            # This 'get' might need to be smarter or we just return the category dict
            if key in self.lib[category]:
                return self.lib[category][key]
            else:
                 # fallback for deep access if user asks for Registry.get("names", "Kezhlot")
                 # but our structure is lib["names"]["Cultures"]["Kezhlot"]...
                 # For now, let's just return the whole category if no key, or specific key if it exists at top level.
                 return self.lib[category].get(key)
        
        return self.lib[category]

registry = Registry()
