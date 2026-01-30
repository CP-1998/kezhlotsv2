import random
import json
class World:
    def __init__(self):
        self.tiles = []
        self.width = 100
        self.height = 100
        self.seed = random.randint(0, 1000000)
        # self.generate(self.width, self.height, self.seed) # Moved to Main

    def generate(self, w, h, seed):
        self.width = w
        self.height = h
        self.seed = seed
        random.seed(seed)
        
        # --- PASS 1: TERRAIN ---
        # Initialize with random noise (Biomes: Plains=0, Wilderness=1, Mountain=2)
        # Weights: Plains 50%, Wilderness 30%, Mountain 20%
        self.tiles = [[random.choices([0, 1, 2], [50, 30, 20])[0] for _ in range(w)] for _ in range(h)]
        
        # Cellular Automata Smoothing
        # Run 5 passes to clump forests and open plains
        for _ in range(5):
            self.smooth_terrain()

        # --- PASS 2: CONTENT ---
        # Place specials with distance constraints
        # 3: Ruins (!), 4: Settlement (+), 5: Hive (&)
        specials_to_spawn = [
            (4, 18),   # 18 Settlements (+)
            (5, 22),   # 22 Hives (&)
            (3, 40),  # 40 Ruins (!)
        ]
        
        existing_locs = [] # List of (x, y) tuples
        
        for type_id, count in specials_to_spawn:
            placed = 0
            attempts = 0
            while placed < count and attempts < 1000:
                attempts += 1
                rx = random.randint(1, w-2) # Avoid edges
                ry = random.randint(1, h-2)
                
                # Check distance to all other specials
                valid = True
                for ex, ey in existing_locs:
                    dist = ((ex - rx)**2 + (ey - ry)**2)**0.5
                    if dist < 10: # Minimum 12 tiles apart
                        valid = False
                        break
                
                if valid:
                    self.tiles[ry][rx] = type_id
                    existing_locs.append((rx, ry))
                    placed += 1
                    
    def smooth_terrain(self):
        new_tiles = [row[:] for row in self.tiles] # Deep copy
        for y in range(self.height):
            for x in range(self.width):
                current_type = self.tiles[y][x]
                
                # Count neighbors of each type
                counts = {0: 0, 1: 0, 2: 0} # Plains, Wild, Mount
                
                for dy in [-1, 0, 1]:
                    for dx in [-1, 0, 1]:
                        if dy == 0 and dx == 0: continue
                        nx, ny = x + dx, y + dy
                        
                        neighbor_val = current_type # Default to self if out of bounds (edge preservation)
                        if 0 <= nx < self.width and 0 <= ny < self.height:
                            neighbor_val = self.tiles[ny][nx]
                        
                        if neighbor_val in counts:
                            counts[neighbor_val] += 1
                
                # Smoothing Rules (Greater than 4 rule)
                # If a neighbor type surrounds this tile (>4), change to that type
                for biome_type, count in counts.items():
                    if count > 4:
                        new_tiles[y][x] = biome_type
                        break
        
        self.tiles = new_tiles
    
    def render(self):
        # Iterate over rows (height) first
        for y in range(self.height):
            # Iterate over columns (width) second
            for x in range(self.width):
                # Map integers to symbols
                tile_val = self.tiles[y][x]
                if tile_val == 0:
                    char = "."
                elif tile_val == 1:
                    char = "#"
                elif tile_val == 2:
                    char = "^"
                elif tile_val == 3:
                    char = "!"
                elif tile_val == 4:
                    char = "+"
                elif tile_val == 5:
                    char = "&"
                else:
                    char = "?"
                print(char, end="")
            print() # Newline after each row
        
    def save_map(self):
        # Save Map
        try:
            with open("gameSaves/map.JSON", "w") as f:
                json.dump({str(self.seed): self.tiles}, f)
            print("Map saved to gameSaves/map.JSON")
        except Exception as e:
            print(f"Failed to save map: {e}")

    def load_map(self):
        try:
            with open("gameSaves/map.JSON", "r") as f:
                data = json.load(f)
                # Data is {"seed": [[tiles]]}
                # We need to extract the first key/value
                seed_str = list(data.keys())[0]
                self.seed = int(seed_str)
                self.tiles = data[seed_str]
                self.width = len(self.tiles[0])
                self.height = len(self.tiles)
                print(f"Map loaded! Seed: {self.seed}")
                return True
        except (FileNotFoundError, IndexError, ValueError, json.JSONDecodeError):
            print("No valid save found. Generating new world.")
            return False
    
world = World()