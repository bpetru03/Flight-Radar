from geo import Continent, Sector

def build_world():
    world = {}

    europe = Continent("Europe")
    europe.add_sector(Sector("North Europe", [[55,-10],[55,30],[70,30],[70,-10]]))
    europe.add_sector(Sector("Central Europe", [[45,-10],[45,30],[55,30],[55,-10]]))
    europe.add_sector(Sector("South Europe", [[35,-10],[35,30],[45,30],[45,-10]]))

    na = Continent("North America")
    na.add_sector(Sector("West NA", [[25,-170],[25,-120],[50,-120],[50,-170]]))
    na.add_sector(Sector("Central NA", [[30,-120],[30,-90],[55,-90],[55,-120]]))
    na.add_sector(Sector("East NA", [[35,-90],[35,-50],[75,-50],[75,-90]]))

    sa = Continent("South America")
    sa.add_sector(Sector("North SA", [[0,-80],[0,-30],[15,-30],[15,-80]]))
    sa.add_sector(Sector("Central SA", [[-20,-80],[-20,-50],[0,-50],[0,-80]]))
    sa.add_sector(Sector("South SA", [[-60,-90],[-60,-30],[-20,-30],[-20,-90]]))

    africa = Continent("Africa")
    africa.add_sector(Sector("North Africa", [[10,-20],[10,55],[37,55],[37,-20]]))
    africa.add_sector(Sector("Central Africa", [[-10,-20],[-10,55],[10,55],[10,-20]]))
    africa.add_sector(Sector("South Africa", [[-35,-20],[-35,55],[-10,55],[-10,-20]]))

    asia = Continent("Asia")
    asia.add_sector(Sector("West Asia", [[5,25],[5,80],[35,80],[35,25]]))
    asia.add_sector(Sector("Central Asia", [[20,80],[20,130],[55,130],[55,80]]))
    asia.add_sector(Sector("East Asia", [[20,130],[20,180],[80,180],[80,130]]))

    australia = Continent("Australia")
    australia.add_sector(Sector("Australia North", [[-25,110],[-25,155],[0,155],[0,110]]))
    australia.add_sector(Sector("Australia South", [[-50,110],[-50,155],[-25,155],[-25,110]]))

    for c in [europe, na, sa, africa, asia, australia]:
        world[c.name] = c

    return world
