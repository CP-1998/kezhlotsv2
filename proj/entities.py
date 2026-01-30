from registry import registry
import random

class Entity:
    def __init__(self, name, type_name, hp, armor, sanity, description, level, position):
        self.name = name
        self.type_name = type_name
        self.hp = hp
        self.armor = armor
        self.sanity = sanity
        self.description = description
        self.level = level
        self.position = position
        self.progression = Progression(level, 0, 100, 0)
    
    def __str__(self):
        return f"{self.name} the {self.type_name} (HP:{self.hp})"
        
    def to_dict(self):
        return {
            "name": self.name,
            "type": self.type_name,
            "hp": self.hp,
            "armor": self.armor,
            "sanity": self.sanity,
            "desc": self.description,
            "level": self.level,
            "pos": self.position,
            "xp": self.progression.experience
        }

class Entities:
    def __init__(self):
        self.active_entities = []
        
    def spawn(self, count=5):
        print(f"Spawning {count} entities...")
        
        # Get Data from Registry
        # entities.JSON structure: { "Kezhlots": { ... }, "Mutated Creature": { ... } }
        entity_lib = registry.get("entities")
        name_lib = registry.get("names")
        
        if not entity_lib or not name_lib:
            print("Error: Content missing!")
            return

        # Flatten templates for easy selection
        # We want to pick from Kezhlots or Mutated Creatures
        all_templates = {}
        for category, temps in entity_lib.items():
            for key, val in temps.items():
                val["category"] = category # Inject category for name lookup
                all_templates[key] = val
        
        for _ in range(count):
            # Pick Random Template
            type_key = random.choice(list(all_templates.keys()))
            template = all_templates[type_key]
            category = template.get("category", "Kezhlot")
            
            # Pick Random Name based on Category
            # Names structure: { "Cultures": { "Kezhlot": [], "Human": [], "Mutated Creature": [] } }
            # We need to map category names if they differ
            target_culture = category 
            if category == "Kezhlots": target_culture = "Kezhlot" # Fix plural mismatch if present
            
            names_list = ["Unknown"]
            try:
                names_list = name_lib["Cultures"][target_culture]["Names"]
            except KeyError:
                # Fallback to any name list or default
                try:
                     names_list = name_lib["Cultures"]["Kezhlot"]["Names"]
                except:
                     pass

            name = random.choice(names_list)
            
            # Create Entity
            ent = Entity(
                name=name,
                type_name=type_key.capitalize(),
                hp=template['hp'],
                armor=template['armor'],
                sanity=template['sanity'],
                description=template['desc'],
                level=1,
                position=(0,0) # Todo: Random valid position
            )
            self.active_entities.append(ent)
            print(f"Spawned: {ent}")

class Progression:
    def __init__(self, level, experience, experience_to_next, add_experience):
        self.level = level
        self.experience = experience
        self.experience_to_next = experience_to_next
        self.add_experience = add_experience

entities = Entities()