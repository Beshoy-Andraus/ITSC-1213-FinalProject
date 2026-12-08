things = {
    "lady": {
        "intro":"As you walk up to the base of the emerald mountain, you spot in the distance a small house; a fireplace is lit and visible through the windows; as you approach this house, you notice an old lady sitting on the porch of this house.",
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
        "run": {
            "lines": "You look at the old lady with caution before quickly running past her house and going into the forest; as you do, you glance back and see a look of confusion and sadness as yet another traveler runs away from her in fear.",
            "next_scene": "bush",
            "bear": True
        },
        "inspect":{
            "lines": "You take a closer look at the old lady, noting the moles on her face and her gray, frazzled hair; she does not seem to have any ill intent towards you.",
            "next_scene": None,
        },
        "talk": {
            "lines": "'Hello there, young traveler! I see you're on your way up the Emerald Mountain. It will certainly be a perilous journey. Do you seek any supplies to assist you in your travels?' (yes/no)",
            "lady_supplies": True,
            "next_scene": "bush"
        }
    },
    "bear": {
        "intro": "As you head deeper into the forest, you stop as you notice a large bush up ahead rustling; you prepare for the worst. As you tense up readying for the worst, a black bear suddenly walks out of the bush, roaring as it is drawn to the commotion as you run through the woods.",
        "fight": {
                "lines": "You quickly rush forwards, attacking the black bear; you successfully ward it off but take 2 damage in the process as it slashes at your chest.",
                "next_scene": "lumberjack",
                "hp_mod": -2,
            },
        "slap": {
            "lines": "You slap the bear across the face; it seems too stunned to do anything; no one has ever slapped it before. Before it can decide what to do next, you run deeper into the forest.",
            "karma_mod": -1,
            "next_scene": "lumberjack",
            },
        "run": {
            "lines": "You run for your life deeper in the woods, unsure if the bear is giving chase or not.",
            "next_scene": "lumberjack",
            
        },
        "inspect":{
            "lines": "You take a closer look at the bear and see it has a thorn in its right paw; you reach out and pull it out, and the bear seems to understand your gesture. Surprisingly, in a deep, gruff voice it says, 'You may have hurt old hag, but I suppose there is still some good in you.' It turns away and leaves, heading into the forest.",
            "karma_mod": 2,
            "next_scene": "lumberjack",
            "bear": False
        },
        "talk": {
            "lines": "You attempt to talk to the black bear, and against all reason, it responds. 'HOW DARE YOU HURT THE OLD HAG!' it screams as it rams you against a tree, knocking you unconscious; you awake a few hours later you awake, your back aching as you have taken 3 damage; the bear is nowhere to be found. You get up and head deeper into the woods.",
            "hp_mod": -3,
            "next_scene": "lumberjack"
        },
        "pet": {
            "lines": "Against all reason and sense, you reach out to pet the bear; it looks at you in confusion as you ruffle the fur on the top of its head. 'Thanks' it mutters offhandedly before slowly walking off deeper into the forest.",
            "next_scene": "lumberjack",
            "karma_mod": 1,
            "bear": False
        }
    },
    "rabbit": {
        "intro": "As you head deeper into the forest, you stop as you notice a large bush up ahead rustling; you prepare for the worst. As you tense up, readying for the worst, you see two furry ears pop up from the bush. It’s a small rabbit!",
        "fight": {
                "lines": "You attack the rabbit. The rabbit gets startled by your hit but manages to scurry away. Your conscience troubles you, and you begin to regret your actions.",
                "next_scene": "lumberjack",
                "karma_mod": -2,
            },
        "slap": {
            "lines": "You slap the rabbit, sending it farther into the bush. The rabbit gets so startled by the slap that it passes out. You walk further into the forest attempting to forget what you just did, but this weighs on your conscience.",
            "karma_mod": -3,
            "next_scene": "lumberjack",
            },
        "run": {
            "lines": "You run away from the rabbit deeper into the forest, terrified. The rabbit gets startled and begins to run away because of your sudden movements. The whole situation is a bit awkward, but you successfully evade the rabbit & continue your journey.",
            "next_scene": "lumberjack", 
        },
        "inspect":{
            "lines": "You inspect the rabbit. It has a very wholesome appearance, with its furry features. Though it seems very easily startled.",
            "next_scene": None
        },
        "talk": {
            "lines": "You attempt to talk to the rabbit. It blankly stares at you & wiggles its ear.",
            "next_scene": None
        },
        "pet": {
            "lines": "You gently pet the rabbit. It jumps, frightened, but recognizes you're not a threat. The rabbit is now comfortable in your presence.",
            "next_scene": "lumberjack",
            "karma_mod": 1
        }
    },
    "lumberjack": {
        "intro": "As you head deeper into the forest, you slam right into the back of a large, muscular lumberjack.",
        "talk":{
            "lines": "You speak with the lumberjack, he’s pretty kind despite his menacing appearance. He says, 'You seem lost boy. There's a village up ahead, there you’ll find plenty of helpful townsfolk for wherever it is your trying to go. Give em a try.'",
            "lines_bear": "As you speak with the lumberjack, you hear the bear rumbling through the woods behind you; the lumberjack shoves you behind him and says, 'There's a town up ahead; run there. I'll hold off the bear.'",
            "next_scene": "goblin"
        },
        "inspect":{
            "lines": "Looking at his size, you recognize he’s actually absurdly large, in a way that doesn't seem human. Your not necessarily the shortest person with a height of 5’11, yet he makes you look like a toddler. He has to be at least 9.5 or 10 feet tall. He has a long & grizzly beard, and seems to be a bit older with heavy forehead & cheek wrinkles. You recognize you’ve been staring for quite a while, and the lumberjack appears confused, saying, 'Uh… you lost or something? There’s a village up ahead. They could help you out. Why dont you give em a try?'",
            "lines_bear": "As you look at the lumberjack, you hear the bear rumbling through the woods behind you; the lumberjack shoves you behind him and says, 'There's a town up ahead; run there. I'll hold off the bear.'",
            "next_scene": "goblin"
        },
        "fight": {
            "lines": "You unsheathe your sword & attack the lumberjack, though the lumberjack grabs the sword before it strikes him & stares at you. He then says, 'And what do you think YOU'RE doing, boy? You must have lost your mind or somethin’. You stay in that position a bit, dumbfounded on how easily he stopped your attack. The lumberjack after a while simply looks down & sighs. 'There’s a village up ahead, and those villagers sure will handle some kid with an attitude.'",
            "lines_bear": "You unsheathe your sword & attack the lumberjack, though the lumberjack grabs the sword before it strikes him & stares at you. He then says, 'And what do you think YOU'RE doing, traveler? You must have lost your mind or somethin’. There’s a village up ahead, and those villagers sure will handle some kid with an attitude.” You begin to head towards the village, but you hear the sounds of the bear rummaging through the forest in the distance, approaching the lumberjack.'",
            "next_scene": "goblin"
        },
        "run":{
            "lines": "You try to zip past the man, but he quickly grabs you by your shirt collar & says, 'Wait! Where are you goin’ off to so quickly? This forest ain't the safest place to be. Down there is a village; if you want safe company then flee to there.” You begin to descend deeper into the forest in the direction of the village.'",
            "lines_bear": "You try to zip past the man, but he quickly grabs you by your shirt collar & says, 'Wait! Where are you goin’ off to so quickly? This forest ain't the safest place to be. Down there is a village; if you want safe company then flee to there.' The lumberjack turns his head around and notices an animal rapidly approaching. He then says, 'Well, now I see why you’ve gone off so fast. Hurry along; I’ll hold em off.'",
            "next_scene":"goblin"
        },
        "slap":{
            "lines": "You speak with the lumberjack, he’s pretty kind despite his menacing appearance. He says, 'You seem lost boy. There's a village up ahead, there you’ll find plenty of helpful townsfolk for wherever it is your trying to go. Give em a try.'",
            "lines_bear": "You get on your tiptoes and slap the man in the head. His chin barely moves, and he simply looks down in confusion. He says, 'You’ve got a bit of a temper don't you? If you weren't a kid, I’d- you know what, never mind. There’s a village up ahead; those villagers will whip a kid like you up into shape.'",
            "next_scene": "goblin"        
        }
    },
    "goblin": {
        "intro": "As you head further out the mountain, you reach a clearing. Up ahead is the town the lumberjack talked about. As you approach this town, a horde of 3 goblins suddenly leap out from the nearby trees, blocking your path forwards.",
        "enemies":3,
        "talk":{
            "lines": "You attempt to speak with the goblins, but they dont seem to understand you; one of them opens its mouth as if to speak, but all it says is 'gobble gob gob lel'",
            "next_scene":None
        },
        "inspect":{
            "lines": "They are goblins.",
            "next_scene": None
        },
        "fight":{
            "lines": "You rush forwards and strike down one of the 3 goblins; as you do, one of the goblins slashes at you with its claws, cutting you along your sword arm. You lose 2 health.",
            "hp_mod": -2,
            "combat": True,
            "next_scene": "village"
        }
    },
    "inventory": {"inspect":{}},
    "village": {
        "intro": "Upon standing in the entrance of the village, you see a sprawling market hub. Many market-goers walk the streets looking at the various stalls. \nSee the blacksmith \nSee the baker \nGo to the tavern \nLeave the village and continue to the sword",
        "blacksmith": {
            "lines": "You walk over to the blacksmith's stall.",
            "next_scene": "blacksmith"
        },
        "baker": {
            "lines": "You walk over to the baker's stall.",
            "next_scene": "baker"
        },
        "tavern": {
            "lines": "You enter the tavern.",
            "next_scene": "tavern"
        },
        "leave": {
            "lines": "You leave the village and continue onto your quest.",
            "next_scene": "cliff"
        }
    },
    "blacksmith":{
        "intro": "'Well, hello there, young traveler.' (type leave to leave)",
        "talk": {
            "lines": "",
            "blacksmith_upgrade": True,
            "next_scene": "village"
        },
        "fight": {
            "lines": "Ss the blacksmith looks at you waiting, you unsheath your sword, and in one smooth motion you cut his head right off his body. As it falls, his eyes are those of shock; the people around you begin screaming, and before you can run away, you see the village guards moving towards you. They grab you by the arms, put you in handcuffs and take you to the prison.",
            "next_scene": "Game Over"
        },
        "run": {
            "lines": "Upon meeting his eyes, you turn and get away as fast as you can back to the village entrance; the people around you look at you in confusion.",
            "next_scene": "village"
        },
        "leave": {
            "lines": "You head back to the village entrance as you ponder what to do next.",
            "next_scene": "village"
        },
        "inspect": {
            "lines": "You meet the kind shop owners eyes.",
            "next_scene": "village"
        },
    },
    "baker": {
        "intro": "'Well, hello there, young traveler. Can I interest you in anything? Before you is his stall with \napples (restores 1 hp, costs 1 gold) \nbread (restores 3 hp, costs 2 gold) \nmeat pies (restores 5 hp, cost 3 gold). (type leave to leave)",
        "talk": {
            "lines": "",
            "baker_talk": True,
            "next_scene": None
        },
        "apple": {
            "lines": "You hand over 1 gold and take an apple. You head back to the village entrance as you ponder what to do next.",
            "buy_item": ("apple", 1, 1),
            "next_scene": "village"
        },
        "bread": {
            "lines": "You hand over 2 gold and take 1 bread. You head back to the village entrance as you ponder what to do next.",
            "buy_item": ("bread", 1, 2),
            "next_scene": "village"
        },
        "pie": {
            "lines": "You hand over 3 gold and take 1 pie. You head back to the village entrance as you ponder what to do next.",
            "buy_item": ("pie", 1, 3),
            "next_scene": "village"
        },
        "fight": {
            "lines": "As the baker looks at you waiting, you unsheath your sword, and in one smooth motion you cut his head right off his body. As it falls, his eyes are those of shock; the people around you begin screaming, and before you can run away, you see the village guards moving towards you. They grab you by the arms, put you in handcuffs and take you to the prison.",
            "next_scene": "Game Over"
        },
        "run": {
            "lines": "Upon meeting his eyes, you turn and get away as fast as you can back to the village entrance; the people around you look at you in confusion.",
            "next_scene": "village"
        },
        "slap": {
            "lines": "The baker looks at you with a look of anger in his eyes, “GET OUT AND DONT COME BACK!” You head back to the village entrance as you ponder what to do next.",
            "baker_banned": True,
            "next_scene": "village"
        },
        "inspect": {
            "lines": "You meet the kind shop owners eyes.",
            "next_scene": "village"
        },
        "leave": {
            "lines": "You head back to the village entrance as you ponder what to do next.",
            "next_scene": "village"
        }
    },
    "tavern": {
        "intro": "You walk in to see a lone man standing in front of a table.",
        "talk": {
            "lines": "'Ah, traveler, tell me, would you perhaps like to gamble?' (y/n)",
            "tavern_gamble": True,
            "next_scene": "village"
        },
        "slap": {
            "lines": "He looks at you with tears in his eyes, 'I suppose I deserve that for all the people I’ve scammed' he hands over 8 gold and leaves the village. You head back to the village entrance as you ponder what to do next.'",
            "gold_mod": 8,
            "tavern_closed": True,
            "next_scene": "village"
        },
        "leave": {
            "lines": "You head back to the village entrance as you ponder what to do next.",
            "next_scene": "village"
        },
        "inspect": {
            "lines": "You look around the dimly lit tavern",
            "next_scene": None
        }
    },
    "bread": {"eat":{"hp_mod": 3}},
    "apple": {"eat":{"hp_mod": 1}},
    "pie": {"eat":{"hp_mod": 5}},
    "cliff": {
        "intro": "Upon leaving the village, you stumble into a cliff. There’s no conceivable way to get up the mountain without climbing. Theres another pathway around it that might lead to the sword, but is covered in trees and is very dark, and danger could be lurking within.",
        "inspect": {
            "lines": "The mountain is very large, it will be very risky climbing it upfront",
            "next_scene": None
        },
        "climb": {
            "lines": "",
            "climb_chance": True
        },
        "run": {
            "lines": "You run around the mountain, into the darkness. You don’t have a clue what awaits you.",
            "next_scene": "child"
        }
    },

    "child": {
        "intro": "You see a dark, small silhoulette within the forest, seemingly that of a child. He appears to be cutting wood.",
        "intro_bear": "You hear a faint sound in the darkness of the forest. It sounds like the cries of a child.",
        "talk": {
            "lines": "You speak to the child. 'Oh, im just collecting some firewood for my dad. He’s a lumberjack. You might’ve met him before you came here. I hope I can get as great as he is one day.'",
            "lines_bear": "You ask the child why he is crying. “My father, he died. I dont know what to do… where to go.” The child begins sobbing harder, and you asked how he died. The child utters the words, “Black bear”. You then hear a rustle of leaves from behind you.",
            "next_scene": "golem",
            "next_scene_bear": "bear_revenge"
        },
        "inspect": {
            "lines": "You stare at the child. You notice the child's facial features & clothing looks similar to the lumberjacks, he must be the son of the lumberjack you met on the way here. The child starts growing uncomfortable from you just standing there, saying, “Um.. Hello? Who are you?”",
            "lines_bear": "You stare at the child, he doesn't seem to be getting any better. You notice the child's facial features & clothing looks similar to the lumberjacks. Maybe this child is the son of the lumberjack? You then hear a rustle of leaves from behind you.",
            "next_scene": None,
            "next_scene_bear": "bear_revenge"
        },
        "run": {
            "lines": "You ignore the child and continue to run deeper through the forest. The child appears indifferent from your sudden appearance, and continues cutting firewood.",
            "lines_bear": "You run past the child swiftly, deciding to not waste time figuring out what was wrong. You hear mass movement on the left of you while you run through the forest, and large animal jumps out at you from the trees!",
            "next_scene": "golem",
            "next_scene_bear": "bear_revenge"
        }
    },

    "bear_revenge": {
        "intro": "The bear from earlier has found you! What should you do?",
        "talk": {
            "lines": "The bear isnt in the mood for conversation. He swiftly charges at you and bites you and threatens the child. Though the bear soon grows annoyed by the child's wailing screams & runs back into the trees. You sit down perplexed for a bit, with the child still screaming, and you eventually decide to simply continue through the pathway.",
            "hp_mod": -3,
            "next_scene": "golem"
        },
        "fight": {
            "lines": "You attack the bear, driving it away from you and the child. You dont know how you did it, but you were successful. The child thanks you for saving him, but he still seems visibly upset. Nonetheless, this gives you strong moral pride.",
            "karma_mod": 3,
            "next_scene": "golem"
        },
        "run": {
            "lines": "You try to evade the bear but it catches you and bites you and threatens the child. Though the bear soon grows annoyed by the child's wailing screams & runs back into the trees. You sit down perplexed for a bit, with the child still screaming, and you eventually decide to simply continue through the pathway.",
            "hp_mod": -3,
            "next_scene": "golem"
        },
        "inspect": {
            "lines": "You stop in your tracks, feeling paralyzed, and attempt to observe the bear and the situation you’ve found yourself in. The bear doesn’t slow down his pursuit however, so he swiftly charges at you and bites you and threatens the child. Though the bear soon grows annoyed by the child's wailing screams & runs back into the trees. You sit down perplexed for a bit, with the child still screaming, and you eventually decide to simply continue through the pathway.",
            "hp_mod": -3,
            "next_scene": "golem"
        }
    },

    "golem": {
        "intro": "You’re almost through this hidden pathway, and you can visibly see a route that leads right to the sword. You are now out of the forest and find yourself on a green, flat plateau. The golden sword shines in front of you and you recognize you are atop the mountain, yet there is a large golem that blocks your path. What should you do?",
        "inspect": {
            "lines": "The golem is huge much larger than the lumberjack. Your not sure if you’d be able to take him with just a sword.",
            "next_scene": None
        },
        "fight": {
            "lines": "You swallow your fears & uncertainties, weild your sword and strike the golem. Your initial attempts at striking the golem prove ineffective, and you take a direct hit from his fist.",
            "hp_mod": -4,
            "golem_fight": True,
            "next_scene": None
        },
        "run": {
            "lines": "You swiftly attempt to run past the golem.",
            "golem_run": True
        },
        "talk": {
            "lines": "You attempt to reason with the golem. The golem remains inanimate, it feels like talking to a brick wall. Though a wall that will punch you for getting too close.",
            "next_scene": None
        },
        "slap": {
            "lines": "You run up to the golem, jump as high as you can and slap the golem in its face. The golems head twists towards its back, serving as a distraction for you to run past him. By the time the golem readjusts it’s head position, you’ve already fled towards the direction of the sword.",
            "next_scene": "sword"
        }
    },

    "sword": {
        "intro": "After all of your hard effort, and varying adventures, you finally find yourself upon the emerald mountain, staring in the golden glow of the blade. You walk over to it.",
        "inspect": {
            "lines": "The sword is beautiful, everything you’ve ever imagined it to be and more.",
            "next_scene": None
        },
        "grab": {
            "lines": "",
            "sword_ending": True,
            "next_scene": "Game Over"
        },
        "slap": {
            "lines": "You run up to the sword and slap it. The sword instantly shoots out of the stone it resided in and floats towards you angrily. It telepathically communicates to you the words, “HOW DARE YOU?!”, turns on its side with its grip pointing towards your chest, and disrespectfully pushes you off of the side of the cliff, causing you to fall and injure your back. You don’t really know why you slapped it in the first place, but you suppose it was kinda funny.",
            "next_scene": "Game Over"
        }
    }
}
