from world import world
from entities import entities
from worldState import worldState
from loop import gameLoop
from registry import registry

def main():
    ## SYSTEM INIT
    registry.load_content()

    ## WORLD GENERATION
    if not world.load_map():
        print("Generating new world...")
        world.generate(world.width, world.height, world.seed)
        world.save_map()
    
    world.render()

    ## ENTITY SPAWNING
    entities.spawn()
    
    ## WORLD STATE
    worldState.update()
    
    ## GAME LOOP
    gameLoop.run()

    pass

if __name__ == "__main__":
    main()    