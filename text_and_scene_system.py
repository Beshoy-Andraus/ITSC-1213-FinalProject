from health import *
from inventory import *
filler = {"i", "me", "my", "the", "a", "an", "this", "that", "some", "to", "at", "with", "on", "in", "into", "from", "for", "of", "around", "away", "up", "am", "want", "try", "going", "go", "just", "please"}
actions = {"leave": "leave", "purchase":"buy", "buy":"buy", "climb": "climb", "scale":"climb","run":"run","sprint":"run","dash":"run","speak":"talk","chat":"talk","chomp":"eat","eat":"eat","devour":"eat","fight":"fight","battle":"fight","swing":"fight","slash":"fight","strike":"fight","stab":"fight","hit":"fight","attack":"fight","inspect":"inspect","consume":"inspect","examine":"inspect","view":"inspect","look":"inspect","examine":"inspect", "pet":"pet", "slap":"slap"}
alies = {
    "golbins" : "goblin",
    "apples": "apple",
    "pies": "pie"
}
current_scene = "Old Lady"
karma = 0
things = {
    "lady": {
        "fight": {
                "lines": "You suddenly strike the old lady & she gets knocked back. She ends up in a daze, and you quickly scurry off into the woods at the base of the mountain before she regains consciousness. Your conscience troubles you, and you begin to regret your actions.",
                "karma_mod": -3,
                "next_scene": "bush",
                "bear": True
                },
        "slap": {
            "lines": "You suddenly slap the old lady, sending her flying into the wall of the house. She falls over in a daze, and you quickly scurry off into the woods at the base of the mountain before she regains consciousness. Your conscience troubles you, and you begin to regret your actions.",
            "karma_mod": -4,
            "next_scene": "bush",
            "bear": True
            },
        "Run": {
            "lines": "You look at the old lady with caution before quickly running past her house and going into the forest; as you do, you glance back and see a look of confusion and sadness as yet another traveler runs away from her in fear.",
            "next_scene": "bush",
            "bear": True
        },
        
    }
}