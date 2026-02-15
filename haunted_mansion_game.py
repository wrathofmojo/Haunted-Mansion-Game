def main():
#Haunted Mansion Game
#By Connor Upshaw

    
# These are my modules. random is important because my code simulates dice rolls at multiple points. time and sys are both for aesthetic purposes, so I can have typewriter text.

    import random
    import time, sys

#Start of Lists and Dictionaries. keepsakes is a base list that already contains all 3 values. user_total_keepsakes will append with each of the items if/when the user collects them. item_values is what will count the total in any of the attempt_escape endings.
    keepsakes = ["Cursed Grimoire", "Emerald Locket", "Antique Goblet"]

    user_total_keepsakes = []

    user_special_values = []

    item_values = {
        'Cursed Grimoire': 100,
        'Emerald Locket': 100,
        'Antique Goblet' : 100
    }

#Start of Variables. chosen_zone was the most useful, because it enables me to use the same dialogue and mention different rooms depending on what path the user has selected.
    chosen_zone = "the dining area"

    keepsake_indicator1 = "Antique Goblet"
    keepsake_indicator2 = "Emerald Locket"
    keepsake_indicator3 = "Cursed Grimoire"



#Start of Functions. Most of the dialogue in the game is included in functions, because I have a lot of looping back and this was the easiest way to avoid having to constantly copy and paste massive blocks of text. 

    def typingPrint(text): #I found this online after it was mentioned in class, and I think it really improves readability.
        for character in text:
            sys.stdout.write(character)
            sys.stdout.flush()
            time.sleep(0.04)
    def typingInput(text):
        for character in text:
            sys.stdout.write(character)
            sys.stdout.flush()
            time.sleep(0.04)
        value = input()
        return value

#This is meant to be a more in-depth intro to the setting, and I only have it play the first time the user selects a room.
    def door_slamming_sequence(chosen_zone):
        typingPrint(f"\n\nYou collect your bearings and hang your sopping coat on the rack, and begin making your way to {chosen_zone}. \nSuddenly, you hear the entry door slam behind you with a violent THUD. You jump five feet in the air, startled. \nYou hastily rationalize that it was probably just the wind. After all, it's very stormy outside.")
        typingInput("\n\n[Press ENTER to continue]")
        typingPrint("\n\nAs you move through the mansion, you notice how decrepit it is. \nThe intricate floral wallpaper is now stained and tattered, floorboards groan with pain as you walk across them, \nand cobwebs hang in every viable corner. The air smells of rot and mildew.\nAdditionally, there is an oppressive darkness around you, and your flashlight can only illuminate small parts of the mansion.")
        typingInput("\n\n[Press ENTER to continue]")
        typingPrint(f"\n\nYou see movement as you shine your flashlight on a doorway; in that brief second, it looked like a human child, creeping about in the shadows. \nYou desperately shine your light around the room, but see and hear nothing else of interest. \nAssuming it to be your imagination, you move on to {chosen_zone}.")
        typingInput("\n\n[Press ENTER to continue]")

#This was the first of the three room functions I wrote, and definitely the most developed. It helped me establish the formula for the rest of the game.
    def dining_room():
        if keepsake_indicator1 in user_total_keepsakes:
            typingPrint("\n\nYou have already obtained what you need from this room.")
            typingInput("\n\n[Press ENTER to continue]")
            between_rooms_branches()                    
        else:
            typingPrint(f"\n\nYou enter a truly massive room, a sudden draft of ice cold air washing over you. \nYour nose is immediately assaulted by the scent of rotting flesh and produce. \nThree large, arching glass windows define the edges of the room in the darkness. The storm continues to vomit rain, \nand it is far louder here than in the rest of the mansion.\nA roaring flash of lighnting suddenly illuminates the entire room.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint(f"\n\nIn its center you see a lengthy mahogany table, covered in a ratty crimson tablecloth. \nIn front of each chair is a platter full of what once was food, but that has now succumbed to the limits of its biology. \n\nWhoever this feast was for, the guests didn't touch any of it.\nYou cover your nose and try your best not to gag.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint(f"\n\nRight when you're about to run far away from this foul place, you see it: \nperched at the far end of the table is a golden goblet. \nIt is adorned with a detailed, jewelled design depicting what look like mythological figures. \n\nAs you shine your flashlight on it, you are shocked to notice that \nthere is a rotting human corpse seated in the chair behind the {keepsakes[2]}.\nBits of flesh hang loosely to the skeleton, and it looks to be very decomposed. \nStrangely, no flies or other scavengers swarm the remains.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nDespite the horrific sight, you take a moment to consider the goblet. It is one of the three keepsakes. Will you take it, or run away and call the police?")   
            dining_room_choice = int(input("\nOptions: (1): Take the goblet. (2): Go anywhere else. [Enter 1, or 2]: "))
            if dining_room_choice == 1:
                typingPrint(f"\n\nYou decide to take the goblet. On shaky legs, you creep towards the far end of the table, \nnever once taking your flashlight off the goblet and the corpse. \nYou reach out and grab ahold of the goblet, which is cold and metallic-smooth to the touch. \n\nYou move to take the keepsake away, when suddenly, a skeletal hand lunges forward. \nBefore you can even react, you feel a death grip tightening around your forearm, trapping you in place.")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint(f"\n\nThe corpse has come to life. A hellish green fire rages in its empty eye-sockets as it regards you. \nYou struggle and squirm, but its grip is like a steel trap.\nIts jaw unhinges as it attempts to speak. Low groans become syllables, and the monster intones: \n\n\'When fields are blanketed in frost, their life drained away... \nWhen livestock turn sick, die in disarray...\nI am the gnawing feeling left behind. I leave villages barren, turn friend into flesh.\nWhat am I?\'\n\n")
                dining_room_riddle = input("[Enter your answer to the riddle. Lowercase, one word]: ")
                if dining_room_riddle == "hunger":
                    typingPrint(f"\nYou solved the riddle and have acquired the {keepsakes[2]}. \n\nThe ghoul's grip loosens for just a second, and you use that opportunity to kick it away. \nBefore it can catch its bearings, you snatch the goblet and sprint out of the dining room. \nThe ghoul croaks out mocking laughter as you make your escape.")
                    user_total_keepsakes.append('Antique Goblet')
                    between_rooms_branches()
                elif dining_room_riddle == "famine":
                    typingPrint(f"\nYou solved the riddle and have acquired the {keepsakes[2]}. \n\nThe ghoul's grip loosens for just a second, and you use that opportunity to kick it away. \nBefore it can catch its bearings, you snatch the goblet and sprint out of the dining room. \nThe ghoul croaks out mocking laughter as you make your escape.")
                    user_total_keepsakes.append('Antique Goblet')
                    between_rooms_branches()
                elif dining_room_riddle == "starvation":
                    typingPrint(f"\nYou solved the riddle and have acquired the {keepsakes[2]}. \n\nThe ghoul's grip loosens for just a second, and you use that opportunity to kick it away. \nBefore it can catch its bearings, you snatch the goblet and sprint out of the dining room. \nThe ghoul croaks out mocking laughter as you make your escape.")
                    user_total_keepsakes.append('Antique Goblet')
                    between_rooms_branches()
                else:
                    typingPrint("\n\'Fool!\' hisses the ghoul. \'I am HUNGER... and I am starving.\' \nThe creature's neck elongates, and its unhinged jaw attempts to clamp around your neck.\nYou will now roll a 6-sided die. If you roll a 4 or greater, you will escape the ghoul's grasp and win the goblet. \nIf not, you will die.")
                    typingInput("\n\n[Press ENTER to continue]")
                    survival_die1 = random.randint(1, 6)
                    print("You rolled a:", survival_die1)
                    typingInput("\n\n[Press ENTER to continue]")
                    if survival_die1 > 3:
                        typingPrint(f"\nYou succeeded the check and obtained the {keepsakes[2]}. \n\nThe ghoul's grip loosens for just a second, and you use that opportunity to kick it away. \nBefore it can catch its bearings, you snatch the goblet and sprint out of the dining room. \nThe ghoul croaks out mocking laughter as you make your escape. Despite your mistake, you are still alive... for now.")
                        user_total_keepsakes.append('Antique Goblet')
                        between_rooms_branches()
                    else:
                        ghost_ending()
            elif dining_room_choice == 2:
                typingPrint("\n\nNot even the most valuable goblet in the world would be worth spending another second in that nightmarish room.")
                between_rooms_branches()
            else:
                print("Invalid choice.")
                dining_room()

#The upstairs function is not as polished as the dining room, but it does the job. This is where I fulfill the list check portion of the assignment, because the program will check if the user has the Cursed Grimoire, and if so will initiate a secret conversation. While not an ending in itself, the functionality is the same. 
    def upstairs():
        if keepsake_indicator2 in user_total_keepsakes:
            typingPrint("\n\nYou have already obtained what you need from this room.")
            typingInput("\n\n[Press ENTER to continue]")
            between_rooms_branches()         
        else:
            typingPrint("\n\nAfter wandering through the maze-like halls of the mansion, " \
            "you come upon an inconspicous, narrow stairwell. \nYou recall that this must be the entrance to the upstairs chambers.\nYou find yourself wondering why, in such a once-palatial estate, the entrance to the master's quarters is so unremarkable. \nPerhaps your grandfather had something to hide? You give it no further thought.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nYou make your way up the carpeted stairway and emerge into a long corridor. " \
            "\nDoors to guest rooms, bathrooms, and studies line both sides.\n\nAt the very end is a beautiful door, its edges lined with an elaborate floral design.\nThe crest of an ouroboros is carved into its center. \nAssuming this to be the entrance to your grandfather's bedroom, you walk across the hall. \nAs you do so, the eyes of portraits lining the walls seem to follow you. \n\nIgnoring them, you open the door.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nAs you enter your grandfather's old bedchambers, \nyou shine your flashlight " \
            "on a standing mirror in the center of the room. \nA ghostly figure stands in the reflection, her long white hair draping to the ground around her bony legs. \nWhen she raises her face to look at you, you see that she is an elderly woman with an exhausted demeanor.\n\nYou stare at eachother in tense silence, neither you nor she moving or saying a word.")
            upstairs_choice = int(input("\nOptions: (1) Approach the mirror. (2) Go anywhere else. [Enter 1, or 2]: "))
            if upstairs_choice == 1:
                typingPrint("\n\nYou decide to approach the mirror. \nYou notice that a gleaming emerald " \
                "locket hangs around the mirror ghost's neck. \nIt looks like one of the keepsakes your " \
                "grandfather mentioned.")
                if "Cursed Grimoire" in user_total_keepsakes:
                    typingPrint("\n\nThe spirit points to your backpack, where the top of the large grimoire " \
                    "pokes out. \nShe speaks in a raspy, ethereal voice. \n\'That book... it was mine, once. " \
                    "Before He took it.\' ")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\'Give it to me, and I will gift you my Emerald Locket without a fight.\' \n" \
                    "\'Trust me when I say that you do not want to leave this mansion with all three keepsakes.\' \n \'I am not meant to tell you that, but it's true. This trade will benefit both of us.\' ")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\nA spectral hand emerges from the mirror, palm extended." \
                                 "Will you hand her the grimoire?")
                    mirror_ghost_offer = int(input("\nOptions: (1): Hand the grimoire to the mirror ghost. (2): Refuse. [Enter 1 or 2]: "))
                    if mirror_ghost_offer == 1:
                        user_total_keepsakes.remove("Cursed Grimoire")
                        user_total_keepsakes.append("Emerald Locket")
                        typingPrint("\n\nYou hand the grimoire to the ghost, and it disappears into the mirror." \
                                    "\nIn return, she removes the emerald locket from around her neck and passes it to you. \nYou take it.\n\nThe ghost woman's face breaks into a sinister grin. \n\'I won't forget this, you know. We will meet again.\'")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\n\'Before you go, one more thing. As thanks for your help, I will provide a " \
                        "hint for later in your journey.\'\n\n\'What he desires most is immortality." \
                        "\'\n\nWith the hint given, the ghost falls silent, appraising her grimoire. " \
                        "\nGreed flashes in her eyes as she flips through the accursed pages." \
                        "\n\nYou leave the room with the locket.")
                        user_special_values.append("Mirror Ghost + Grimoire")
                        between_rooms_branches()
                    else:
                        typingPrint("\'A shame, truly. Perhaps the next one he sends will show greater wisdom.\' \nShe clears her throat, regarding you with a cold gaze. \n\n\'If you want this emerald locket, you will need to earn it. \nSolve my riddle, and I shall give it to you.\' \n\n\'I steal your life away,\nYet you need me to survive.\nI am ten-thousand little deaths.\'\nWhat am I?\n")
                        upstairs_riddle = input("[Enter your answer to the riddle. Lowercase, one word]: ")
                        if upstairs_riddle == "sleep":
                            typingPrint("\n\nThe ghost yawns. \'Yes. Sleep. It is what he took from me when he trapped me here.\' \n\'Words cannot describe how I yearn to rest... to feel the sweet release of death, once and for all.\'")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nShe removes the locket from around her pale neck.\nHer hand emerges from the mirror, offering the keepsake to you.\n\nYou take it.")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nShe regards you thoughtfully. \'Perhaps you have the will to help me.\' \nShe points to her right, and you shine your flashlight on a large fireplace against the wall. \n\nA medieval battle axe is mounted above it.\'Do you see the axe? Take it, and smash this mirror.\' \n\'Please, my existence is misery. I helped you, didn't I? So why don't you return the favor?\'")
                            user_total_keepsakes.append("Emerald Locket")
                            ghost_execution = int(input("\nOptions: (1) Smash the mirror. (2) Leave silently with the locket. [Enter 1 or 2]: "))
                            if ghost_execution == 1:
                               typingPrint("\n\nYou walk across the room and pull the axe from its mount. \nIts blade is rusted, and the handle feels rough and scratchy. \nAs you approach the mirror, the ghost woman bursts into maniacal laughter. \n\n\'Oh, he is going to HATE this! I can't wait to see the look on his face when he knows what you've done.\'") 
                               typingInput("\n\n[Press ENTER to continue]")
                               typingPrint("\n\nThe mirror ghost closes her eyes as you raise the axe over your head, her hands clasped in prayer.\nShe is whispering something under her breath.\nYour hands shake slightly, but you harden your resolve and bring the blade crashing down on the mirror. \n\nIt shatters into a thousand shards of glass, and the image of the woman vanishes. \nA spectral blue light seems to cling to the shards for a moment, before dissipating into a cloud of ghostly gas.\nAll that remains is a shattered mirror. It is now too late to change what's happened. \n\nYour work done, you drop the axe and leave the upstairs quarters.")
                               between_rooms_branches()
                            else:
                                typingPrint(f"\n\nYou ignore the ghost and leave the room with the {keepsakes[1]}. \nHer weary eyes glare after you as you leave your grandfather's bedroom and return to the rest of the mansion.")
                                between_rooms_branches()
                        else:
                            typingPrint("\n\n\'Well, you got it wrong, idiot. Shocker.\' \nShe yawns. \'I'm going to kill you now.\'")
                            typingPrint("\n\nYou will now roll a 6-sided die. \nIf you roll a 4 or greater, you will escape the mirror ghost and take the emerald locket. \nIf not, you will die.")
                            typingInput("\n\n[Press ENTER to continue]")
                            survival_die2 = random.randint(1, 6)
                            print("You rolled a:", survival_die2)
                            typingInput("\n\n[Press ENTER to continue]")
                            if survival_die2 > 3:
                                typingPrint(f"\n\nThe ghost's eyes turn inky black and she holds up a malnourished hand. \nA lance of frost begins to form in her palm, but she seems to hesitate. \nThen the frost disapears, and she shakes her head. \n\n\'You know what? Screw the consequences, I'm done obeying that traitor.\'")
                                typingInput("\n\n[Press ENTER to continue]")
                                typingPrint("\n\nShe removes the locket from around her pale neck.\nHer hand emerges from the mirror, offering the keepsake to you. \n\nTerrified, you snatch the necklace quickly. \nThe ghost waves her hand at you dismissively. \n\'Now scram, before I change my mind!\' \n\nYou run out of there as fast as you can, and flee down the stairwell.")
                                user_total_keepsakes.append("Emerald Locket")
                                between_rooms_branches()
                            else:
                                typingPrint("\n\nThe ghost's eyes turn inky black and she holds up a malnourished hand. \nA lance of frost shoots out from her palm, rapidly exits the mirror and flies through your chest. \nSuddenly, you feel your heart freeze over, then your veins, and then your internal organs. \nThe frost spreads fast and is merciless. \nYou collapse to the ground, dead.")
                                ghost_ending()
                else:
                    typingPrint("\n\nThe ghost clears her throat, regarding you with a cold gaze. \nWhen at last she speaks, her voice is raspy and resigned. \n\n\'I assume you're here to take this locket, yes?\' \n\'You will need to earn it. Solve my riddle, and I shall give it to you:\' \n\n\'I steal your life away,\nYet you need me to survive.\nI am ten-thousand little deaths. \nWhat am I?")        
                    upstairs_riddle = input("\n\n[Enter your answer to the riddle. Lowercase, one word]: ")
                    if upstairs_riddle == "sleep":
                        typingPrint("\n\nThe ghost yawns. \'Yes. Sleep. It is what he took from me when he trapped me here.\' \n\'Words cannot describe how I yearn to rest... to feel the sweet release of death, once and for all.\'")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nShe removes the locket from around her pale neck.\nHer hand emerges from the mirror, offering the keepsake to you.\n\nYou take it.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nShe regards you thoughtfully. \'Perhaps you have the will to help me.\' \nShe points to her right, and you shine your flashlight on a large fireplace against the wall. \n\nA medieval battle axe is mounted above it.\'Do you see the axe? Take it, and smash this mirror.\' \n\'Please, my existence is misery. I helped you, didn't I? So why don't you return the favor?\'")
                        user_total_keepsakes.append("Emerald Locket")
                        ghost_execution = int(input("\nOptions: (1) Smash the mirror. (2) Leave silently with the locket. [Enter 1 or 2]: "))
                        if ghost_execution == 1:
                            typingPrint("\n\nYou walk across the room and pull the axe from its mount. \nIt's blade is rusted, and the handle feels rough and scratchy. \nAs you approach the mirror, the ghost woman bursts into maniacal laughter. \n\n\'Oh, he is going to HATE this! I can't wait to see the look on his face when he knows what you've done.\'") 
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nThe mirror ghost closes her eyes as you raise the axe over your head, her hands clasped in prayer.\nShe is whispering something under her breath.\nYour hands shake slightly, but you harden your resolve and bring the blade crashing down on the mirror. \n\nThe mirror shatters into a thousand shards of glass, and the image of the woman vanishes. \nA spectral blue light seems to cling to the shards for a moment, before dissipating into a cloud of gas.\nAll that remains is a shattered mirror. \n\nYour work done, you drop the axe and leave the upstairs quarters.")
                            between_rooms_branches()
                        else:
                            typingPrint(f"\n\nYou ignore the ghost and leave the room with the {keepsakes[1]}. \nHer weary eyes glare after you as you leave your grandfather's bedroom and return to the rest of the mansion.")
                            between_rooms_branches()
                    else:
                        typingPrint("\n\n\'Well, you got it wrong, idiot. Shocker.\' \nShe yawns. \'I'm going to kill you now.\'")
                        typingPrint("\n\nYou will now roll a 6-sided die. \nIf you roll a 4 or greater, you will escape the mirror ghost and take the emerald locket. \nIf not, you will die.")
                        typingInput("\n\n[Press ENTER to continue]")
                        survival_die2 = random.randint(1, 6)
                        print("You rolled a:", survival_die2)
                        typingInput("\n\n[Press ENTER to continue]")
                        if survival_die2 > 3:
                            typingPrint(f"\n\nThe ghost's eyes turn inky black and she holds up a malnourished hand. \nA lance of frost begins to form in her palm, but she seems to hesitate. \nThen the frost disapears, and she shakes her head. \n\n\'You know what? Screw the consequences, I'm done obeying that traitor.\'")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nShe removes the locket from around her pale neck.\nHer hand emerges from the mirror, offering the keepsake to you. \n\nTerrified, you snatch the necklace quickly. \nThe ghost waves her hand at you dismissively. \n\'Now scram, before I change my mind!\' \n\nYou run out of there as fast as you can, and flee down the stairwell.")
                            user_total_keepsakes.append("Emerald Locket")
                            between_rooms_branches()
                        else:
                            typingPrint("\n\nThe ghost's eyes turn inky black and she holds up a malnourished hand. \nA lance of frost shoots out from her palm, rapidly exits the mirror and flies through your chest. \nSuddenly, you feel your heart freeze over, then your veins, and then your internal organs. \nThe frost spreads fast and is merciless. \nYou collapse to the ground, dead.")
                            ghost_ending()
            elif upstairs_choice == 2:
                between_rooms_branches()
            else:
                print("Invalid choice.")
                upstairs()

#By the time I wrote this room function, my creativity was drained, and I was almost out of time. Still, it works just as well as the other two routes.
    def m_library(): 
        if keepsake_indicator3 in user_total_keepsakes:
            typingPrint("\n\nYou have already obtained what you need from this room.")
            typingInput("\n\n[Press ENTER to continue]")
            between_rooms_branches()         
        elif "Library Check" in user_special_values:
            typingPrint("\n\nYou have already obtained what you need from this room.")
            typingInput("\n\n[Press ENTER to continue]")
            between_rooms_branches()                    
        else:
            typingPrint("\n\nWhen you step through the open door to the library, you emerge into a wide, circular tower. \nDozens of shelves are piled high with ancient tomes, and extend upwards at least \nfifty feet, all the way to the tower's vaulted ceiling. \nThe familiar scent of old books washes over you.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nIn the center of the library is a sketchy wooden stairwell, held up by a couple of thin support beams. \nThese stairs extend from the tiled floor to the top of the tower, \nwith multiple branching platforms that connect to various bookshelves.\n\nGiant cobwebs blanket the room, dangling across the library's surfaces \nand connecting the shelves and furniture in intricate patterns. \nMany of the webs are far larger than a human.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nYour grandfather mentioned in his will that a book of particular importance is kept in this place. \n\nHe said that it is held on a pedestal at the top of the tower, \nwhich means you will need to ascend the rickety staircase if you are to obtain it.\nHowever, the sight of the unusually large spider webs fills you with a certain dread. \n\nWhat will you do?")
            library_choice = int(input("\nOptions: (1): Ascend the stairwell. (2): Go anywhere else. [Enter 1 or 2]: "))
            if library_choice == 1:
                typingPrint("\n\nYou ascend the staircase. \nWhen you are about twenty feet off the ground, a step snaps under your weight. \nIt plummets down a story, and is caught in the sticky net of a web before it can hit the ground.\n\nYou narrowly avoid a devastating fall, catching your balance against the rail of the stairway. \nYou nervously note that you're only about a third of the way up.")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint("\n\nAfter several minutes of careful climbing, you make it to the top of the stairs with no further issue. \nYou emerge onto a wide, circular wooden platform. \nIn its center is a tall stone pedestal, which holds a strange book. \n\nIt looks to be bound in wrinkled leather, with a scarlet runic symbol painted messily on its cover.")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint("\n\nAbove you, a great mass of spider webs stretch taut across the vaulted ceiling. Several dozen large cocoons hang above. \nTo your horror, you note that some look to be the size of small animals. \nTo your even greater horror, others resemble mummified human corpses.\n\nSomething large shifts above you, as if reacting to your presence.\n\nWhat will you do?")
                run_away = int(input("\nOptions: (1) Take the grimoire. (2) Give into fear, and run back down the stairs. [Enter 1 or 2]: "))
                if run_away == 1:
                    typingPrint("\n\nDespite your terror, you choose to take the grimoire. You creep forward, trying to make as little noise as possible. \n\nYou are about five feet away from the pedestal when a shadowed figure descends from the webs above, \nattached to a thin string.")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\nWhen it emerges into the light of your flashlight, you see that it is a little boy, \nprobably around eight years old. \nYou recognize him as the child you caught a glimpse of earlier. \nHe is dressed in tattered clothing, with a messy head of deep brown hair. \n\nHe beams at you with an innocent smile.")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\n\'Hello, stranger! Welcome to my tower!\' He extends his arms. \n\'It is magnificent, is it not?\' Not waiting for an answer, he clears his throat, and continues. \n\'I have a test for you! If you pass, you get a reward. If not... I get a reward! Sound good?\'")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\n\'Well, here goes! Ahem.\' \n\n\'In the pursuit of knowledge, many brave men have floundered in the dark... \n...As a great terror consumed their will to persist.\nI am the dark world that crushes the seeker's light,\nForcing it into obscurity.\nI am the curse that knowledge begets.\'\nWhat am I?")
                    library_riddle = input("\n\n[Enter your answer to the riddle. Lowercase, one or two words]: ")
                    if library_riddle == "doubt": 
                        typingPrint(f"\n\nYou passed the riddle and obtained the {keepsakes[0]}. \n\nThe child claps his hands in mock applause. \n\'Bravo, stranger! I'm so happy for you! You get to live.\' \n\nSomething like hunger flashes through his eyes for a moment, but it is soon replaced with the appearence of childlike innocence. \n\'If I might offer a piece of advice: don't come back here again, OK? Cheers!\' \n\nAnd with that, the boy is pulled wordlessly up into the mass of webs above.")
                        typingInput("\n\n[Press ENTER to continue]")
                        user_special_values.append("Library Check")
                        user_total_keepsakes.append("Cursed Grimoire")
                        between_rooms_branches()
                    elif library_riddle == "uncertainty":
                        typingPrint(f"\n\nYou passed the riddle and obtained the {keepsakes[0]}. \n\nThe child claps his hands in mock applause. \n\'Bravo, stranger! I'm so happy for you! You get to live.\' \n\nSomething like hunger flashes through his eyes for a moment, \nbut it is soon replaced with the appearence of childlike innocence. \n\'If I might offer a piece of advice: don't come back here again, OK? Cheers!\' \n\nAnd with that, the boy is pulled wordlessly up into the mass of webs above.")
                        typingInput("\n\n[Press ENTER to continue]")
                        user_total_keepsakes.append("Cursed Grimoire")
                        user_special_values.append("Library Check")
                        between_rooms_branches()
                    elif library_riddle == "the unknown":
                        typingPrint(f"\n\nYou passed the riddle and obtained the {keepsakes[0]}. \n\nThe child claps his hands in mock applause. \n\'Bravo, stranger! I'm so happy for you! You get to live.\' \n\nSomething like hunger flashes through his eyes for a moment, \nbut it is soon replaced with the appearence of childlike innocence. \n\'If I might offer a piece of advice: don't come back here again, OK? Cheers!\' \n\nAnd with that, the boy is pulled wordlessly up into the mass of webs above.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint(f"\n\nYou take the {keepsakes[0]} from it's pedestal, dusting off the cover. As you hold it, a feeling of dread runs through you. \nWhatever is in those cursed pages, you intuitively know that it is not for human eyes.\n\nYou reluctantly stuff it in your pack and carefuly descend the stairs, leaving the library behind.")
                        user_total_keepsakes.append("Cursed Grimoire")
                        user_special_values.append("Library Check")                        
                        between_rooms_branches()                         
                    else:
                        typingPrint("\n\nThe child breaks into a broad, predatory grin. \'Ah, well. I guess I win after all!\' \n\nThe child's body twists, his limbs contorting as eight long, jet-black legs extend from his ribcage. \nWithin seconds, the child disguise is shedded like a snake skin, pieces falling to the ground. \nWhat is left behind is a gigantic, spindly arachnid. \nIt affixes its glowing red eyes upon you. \n\nAnd then, it charges you, forelegs outstretched, chelicerae gnashing.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("You will now roll a 6-sided die. If you roll a 4 or greater, you will not become the spider's prey. \nIf you fail, you will become its living juice box.")
                        survival_die3 = random.randint(1, 6)
                        print("\nYou rolled a:", survival_die3)
                        typingInput("\n\n[Press ENTER to continue]")
                        if survival_die3 > 3:
                            typingPrint(f"\n\nYou succeed the check and obtain the {keepsakes[0]}. \nRight as the spider strikes, you duck out of the way and run past it, snatching the grimoire from its pedestal.\nMassive legs bound towards you at incredible speed. You have almost no time to escape before it will catch you.\nWhat will you do?")
                            spider_escape = int(input("\nOptions: (1) Run down the stairs. (2) Take a leap of faith. (3) Fight the spider. [Enter 1, 2, or 3]: "))
                            if spider_escape == 1: 
                                typingPrint("\n\nNot wanting to try anything too crazy, you run back down the stairs.\n\nYet, the spider is far faster than you, and very nimble. \nIt easily outruns you, and a barbed forelimb pierces your leg.")
                                typingInput("\n\n[Press ENTER to continue]")
                                typingPrint("\n\n\'Mmmm... you look delicious, stranger...\' it rumbles. \'I will feast well tonight.\' \nIts legs wrap around you, and it pulls you into the darkness above.\n\nIt expertly wraps layers of silk around you. \nYou struggle and scream, to the best of your ability, but the venom soon makes you unable to move a muscle.")
                                typingInput("\n\nPress ENTER to continue]")
                                typingPrint("\n\nYou die within a few hours, but that is not the end. \nYour spirit remains trapped in the cocoon, forced to watch in horror as the lifeblood is slowly sucked from your husk. \nEventually there is nothing left to eat; yet the spider does not let you go. \n\nIt is a vain creature, and you are its trophy. Your soul will remain trapped here until it tires of you. \n\nTHE END")
                            elif spider_escape == 2: 
                                typingPrint("Over the edge of the platform, you can see a dense web about fifty feet down. \nIf you jump from this high, it might soften your fall.")
                                typingInput("\n\n[Press ENTER to continue]")
                                typingPrint("\n\nBelieving it to be your only hope, you take the plunge.\n\nYour moment of bravery proves to be succesful. When you hit the web, it slows your descent momentarily, \njust enough to break through and land safely on the ground. \nYou glance up, and see the spider spindling down towards you.")
                                typingInput("\n\n[Press ENTER to continue]")
                                typingPrint("\n\nYou race through the door that leads out of the library, \nand immediately slam it shut and click the lock in place. \nIt is a thick metal door, clearly meant for keeping something dangerous trapped within.\n\nYou hear scraping on the other side, and you are not about to stick around and find out if it can break through.")
                                user_special_values.append("Library Check")
                                user_total_keepsakes.append("Cursed Grimoire")
                                between_rooms_branches()
                            else:
                                 typingInput("\n\n[Press ENTER to continue]")
                                 typingPrint("\n\nFor a lack of better options, you decide to make a last stand. \nYou don't have any weapons on you, so you raise your fists and prepare for battle. \n\'Have at thee!\' you yell. \n\nIt doesn't go well. \nThe spider chuckles darkly, and then rushes forward at blinding speed. It skewers you.")
                                 typingInput("\n\n[Press ENTER to continue]")
                                 typingPrint("\n\n\'Mmmm... I've always liked spicy food,\' it rumbles. \'I will feast well tonight.\' \nIts legs wrap around you, and it pulls you into the darkness above.\n\nIt expertly wraps layers of silk around you. \nYou struggle and scream, to the best of your ability, but the venom soon makes you unable to move a muscle.")
                                 typingInput("\n\nPress ENTER to continue]")
                                 typingPrint("\n\nYou die within a few hours, but that is not the end. \nYour spirit remains trapped in the cocoon, forced to watch in horror as the lifeblood is slowly sucked from your husk. \nEventually there is nothing left to eat; yet the spider does not let you go. \n\nIt is a vain creature, and you are its trophy. Your soul will remain trapped here until it tires of you.\n\nTHE END")
                        else:
                            typingPrint("\n\nThe spider bounds forward with murderous glee and chomps down on your shoulder. \nYou cry out in pain and try to shove it away, but the monster is much too massive for it to have any effect. \nThe paralytic venom enters your blood stream.")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\n\'Mmmm... you look delicious, stranger...\' it rumbles. \'I will feast well tonight.\' \nIts legs wrap around you, and it pulls you into the darkness above.\n\nIt expertly wraps layers of silk around you. \nYou struggle and scream, to the best of your ability, but the venom soon makes you unable to move a muscle.")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nYou die within a few hours, but that is not the end. \nYour spirit remains trapped in the cocoon, forced to watch in horror as the lifeblood is slowly sucked from your husk. \nEventually there is nothing left to eat; yet the spider does not let you go. \n\nIt is a vain creature, and you are its trophy. Your soul will remain trapped here until it tires of you. \n\nTHE END")
                else:
                    typingPrint("\n\nYou REALLY don't like the look of this. \nYou turn on your heel and abandon all caution as fight or flight kicks in. \nYou bound down the stairs, your heart pumping in your chest.")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\nYou hear a loud snap under your feet. \nOne of the steps has given way, and this time, there is nothing for you to catch. \n\nYou plummet like a stone, and the ground reaches up to meet you.\nThere is a sickening crunch, and then everything goes black.")
                    typingInput("\n\n[Press ENTER to continue]")
                    ghost_ending()
            else:
                typingPrint("You don't like the look of this. It would probably be best to try somewhere else.")
                between_rooms_branches()

#This helps link all the rooms in the mansion so the user can collect as many, or as few, items as they want.
    def between_rooms_branches():
        typingPrint("\n\nYou are now free to explore the other wings of the mansion. \nOr, if you are traumatized after what you've experienced, you can try leaving.\n")
        branching1 = int(input("Options: (1) Go to the dining room. (2) Go upstairs. (3) Go to the library. (4) Flee the mansion. [Enter 1, 2, 3, or 4:] "))
        if branching1 == 1: 
            typingPrint("\n\nYou decide to go to the dining room. You remember it from your visits as a child, \nand wonder how much its grandiosity has faded in the years past.")
            dining_room()
        elif branching1 == 2: 
            typingPrint("\n\nYou decide to go to the upstairs chambers. Hopefully, you'll find your grandfather's keepsake there.")
            upstairs()
        elif branching1 == 3:
            typingPrint("\n\nYou decide to go to the grand library of the estate. \nYour grandfather said in his will that a very important book is kept there.")
            m_library()
        else:
            typingPrint("\n\nAfter what you've just seen, you can't continue on like nothing's happened. \nYou need to get as far away from this hellish place as you can.")
            attempting_escape_endings()

#Outside of the bad ghost ending you can get from failing a roll, these are all three of the other endings. They use the appended list and the integers from the dictionary to determine what ending the user gets.
    def attempting_escape_endings():
        typingPrint("\n\nYou push open the main doors to the mansion. The rain has stopped, and the clouds are parting.\nIn the distance, you see crimson sunlight spilling out between the rolling hills.")
        typingInput("\n\n[Press ENTER to continue]")
        total_value = sum(item_values.get(item) for item in user_total_keepsakes)
        if total_value == 300:
            print("\n\n[You have acquired the following keepsakes:]\n", user_total_keepsakes)
            typingPrint("\n\nYou feel very confident in yourself as you emerge onto the porch. \nAfter all, you have conquered the supernatural terrors of your grandfather's mansion, \nAND found all three of the heirlooms you were after! \n\'Now all I need to do is sell this stuff, and I'll be set for life,\' you tell yourself. \nThe worst of your life is now over. It can only be smooth sailing from here.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\n...Or so you think. You see the twin serpent columns once again, \nonly this time their heads are raised, ruby eyes staring right at you.\nAt the same time, a man is climbing the steps to the mansion. \nHis bones creak and snap as he walks, and his skin is unnaturally pale; like a corpse awoken from the morgue. \nYou realize in horror that it's your grandfather, looking exactly like he did the night of his funeral. \n")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nYou are frozen in stunned silence. Your grandfather cocks his head at you with a sickly snap. \n\'Well done, child. You have fulfilled... your birthright.\' \nHis serene death mask bends into an inhuman grin. \'Now I will claim mine.\'")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nThe three keepsakes float out of your bag, glowing with a sickly green light. \nYour grandfather then begins to chant in a strange language, and the serpents coil around you, locking you in place. \n\nAs this strange ritual commences, you feel your soul leaving your body.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nA black cloud propels itself from your grandfather's open mouth and into your own. \nYou can feel it taking over, pushing you out. Within moments, you somehow know that your body will no longer be your own. \n\n\'Thanks for letting me in, child,\' whispers a voice in your head. \n\'I must now return to my studies. You are dismissed.\'\n\nThe ritual now complete, you are ejected from your body like leftover garbage. \n\nTHE END")
        elif 100 <= total_value < 300:
            print("\n\n[You have acquired the following keepsakes:]\n\n", user_total_keepsakes)
            typingPrint("\n\nYou walk out onto the porch, having only partially achieved your grandfather's wishes. \nYou tell yourself that perhaps it's for the best; you don't know if you could've survived another minute in this evil place.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nYou descend the steps without issue, and your boots plop against the muddy trail. \nAs you walk past the twin snake columns that mark the entryway, you swear you hear faint whispering and a quiet hiss. \nEven stranger, you feel a sudden lightness in your pack. \n\nWill you risk a brief glance back to see what is happening, or continue forward without looking back?\n\n")
            look_back_choice = int(input("(1) Glance back. (2) Continue forward. [Enter 1 or 2]: "))
            if look_back_choice == 1:
                typingPrint("\n\nYour curiosity gets the better of you, and you decide to look back at what is happening. \nWhat you see almost causes you to fall backwards in the mud.")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint("\n\nA living cadaver stands hunched over on the porch, watching you with unblinking, pitch-black eyes. \nHis skin is unnaturally pale, and his expression is the same serene visage you saw at the funeral. \nIt is your grandfather, or at least, something resembling him.\n\nAt his feet sit the keepsakes you collected, which must be why your pack feels so empty. \nThe objects glow with an ethereal green light.")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint("\n\nA long, tense silence builds between you. Finally, he speaks. \n\'You have failed in your mission, child,\' he rasps in a voice like the grave. \n\'...And you were foolish enough to fear the unknown.\' \n\nHe tilts his head thoughtfully. \'Still, you have helped me tonight, so I will grant you a final chance.\'")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint("\n\nAs he speaks these words, the two bronze serpents slide down the pillars and advance towards you, \nslithering around you in a closing circle. You don't dare to move even an inch.\n\nYour grandfather speaks again. \'If you can correctly answer my question, I will allow you to leave. Now: what is it I seek?\'\n\n")
                final_riddle = typingInput("[Enter what he seeks, one word, lowercase]: ")
                if final_riddle == "immortality":
                    typingPrint("\n\n\'Hmm... how curious,\' he muses. \'You must have conspired with Ethel...\' \n\'Still, you've surprised me. You're free to go.\'")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\nAfter all that you've seen, you're not just going to take his word for it. \n\nOver the course of several excruciating minutes, you bound through the muddy forest, stumbling over sticks and stones. \nAt last, you find yourself at the estate's private driveway. Your car sits untouched, a beacon of safety.")
                    typingPrint("\n\nThe drive home is an uneventful two hours, as you cruise through winding country roads through misty mountains, blanketed by morning sunlight.\nBy the time you make it home, you find that a thick fog has obscured parts of your mind. \n\nYou don't remember what exactly happened in the mansion, only that you never did find those keepsakes.")
                    typingInput("\n\n[Press ENTER to continue]")
                    if "Mirror Ghost + Grimoire" in user_special_values:
                        typingPrint("\n\nYou push thoughts of the mansion from your mind and return to your uneventful life. \nSoon you forget that the mansion even exists, and then you forget about your late grandfather altogether. \n\nYet, every night, you have vivid nightmares of a strange estate, nestled away in the depths of the woods.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nIt is 11:34 pm. You are standing over your bathroom sink, examining your reflection in the mirror. \nYou try desperately to recall the events of that strange night two weeks ago as you brush your teeth, but nothing comes up. \n\nAll you remember is an all-encompassing feeling of dread.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nYou turn off the sink faucet and flip the bathroom light switch off. \nYou begin to leave the bathroom, when you see something out of the corner of your eye. \n\nThere's a shape in the mirror: in the darkness, you can barely make it out, besides that it is tall and white.")
                        typingInput("\n\n[Press ENTER to continue]")                           
                        typingPrint("\n\nHeart pounding, you flip the light switch back on.\nThrough the mirror, in the far corner of the room, \nyou see a middle--aged woman with flowing white hair that hangs to her feet. \nClasped in her hand is a leatherbound tome. \nShe looks up at you with wild azure eyes. They course with power. \n\n\'I told you we would meet again...\'\n\nSuddenly, she lunges through the mirror and grabs ahold of your shoulders, \ntugging with a strength far greater than her appearence would suggest.\nShe pulls you into the mirror. ")
                        typingInput("\n\n[Press ENTER to continue]")                                                       
                        typingPrint("\n\nFor the first time in your life, you are finally wide awake. \n\nTHE END.")                    
                    else:
                        typingPrint("\n\nYou push thoughts of the mansion from your mind and return to your uneventful life. \nSoon you forget that the mansion even exists, and then you forget about your late grandfather altogether. \n\nYet, every night, you have vivid nightmares of a strange estate, nestled away in the depths of the woods. \n\nTHE END")
                else:
                    typingPrint("\n\nThe creature that looks like your grandfather shakes his head slowly, a calm expression still plastered on his face. \nThe twin serpents coil, ready to strike.\n\nYou will now roll a 6-sided die. If you roll a 4 or greater, you will escape the serpents and run to your car. \nIf not, you will die.\n\n")
                    survival_die4 = random.randint(1, 6)
                    print("You rolled a:", survival_die4)
                    typingInput("\n\n[Press ENTER to continue]")
                    if survival_die4 > 3:
                        typingPrint("\n\nYou sidestep away from the two serpents just as they strike, and they crash into each other instead of your flesh. \nYou take this momentary distraction to sprint away as fast as you can.\n\nOver the course of several excruciating minutes, you bound through the muddy forest, stumbling over sticks and stones. \nAt last, you find yourself at the estate's private driveway. Your car sits untouched, a beacon of safety.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nThe drive home is an uneventful two hours, as you cruise through winding country roads through misty mountains, blanketed by morning sunlight.\nBy the time you make it home, you find that a thick fog has obscured parts of your mind. \n\nYou don't remember what exactly happened in the mansion, only that you never did find those keepsakes.")
                        typingInput("\n\n[Press ENTER to continue]")
                        if "Mirror Ghost + Grimoire" in user_special_values:
                            typingPrint("\n\nYou push thoughts of the mansion from your mind and return to your uneventful life. \nSoon you forget that the mansion even exists, and then you forget about your late grandfather altogether. \n\nYet, every night, you have vivid nightmares of a strange estate, nestled away in the depths of the woods.")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nIt is 11:34 pm. You are standing over your bathroom sink, examining your reflection in the mirror. \nYou try desperately to recall the events of that strange night two weeks ago as you brush your teeth, but nothing comes up. \n\nAll you remember is an all-encompassing feeling of dread.")
                            typingInput("\n\n[Press ENTER to continue]")
                            typingPrint("\n\nYou turn off the sink faucet and flip the bathroom light switch off. \nYou begin to leave the bathroom, when you see something out of the corner of your eye. \n\nThere's a shape in the mirror: in the darkness, you can barely make it out, besides that it is tall and white.")
                            typingInput("\n\n[Press ENTER to continue]")                           
                            typingPrint("\n\nHeart pounding, you flip the light switch back on.\nThrough the mirror, in the far corner of the room, \nyou see a middle--aged woman with flowing white hair that hangs to her feet. \nClasped in her hand is a leatherbound tome. \nShe looks up at you with wild azure eyes. They course with power. \n\n\'I told you we would meet again...\'\n\nSuddenly, she lunges through the mirror and grabs ahold of your shoulders, \ntugging with a strength far greater than her appearence would suggest.\nShe pulls you into the mirror. ")
                            typingInput("\n\n[Press ENTER to continue]")                                                       
                            typingPrint("\n\nFor the first time in your life, you are finally wide awake. \n\nTHE END.")
                        else:
                            typingPrint("\n\nYou push thoughts of the mansion from your mind and return to your uneventful life. \nSoon you forget that the mansion even exists, and then you forget about your late grandfather altogether. \n\nYet, every night, you have vivid nightmares of a strange estate, nestled away in the depths of the woods. \n\nTHE END")
                    else:
                        typingPrint("\n\nThe serpents strike simultaneously, their long bronze fangs piercing through skin and bone. Your death is slow and excruciating. All the while, your grandfather's cadaver stands over you, expression unreadable. His pale face is the last thing you ever see. \n\nTHE END")
            else:
                typingPrint("\n\nAfter everything you've been through, you don't want to risk it. \nYou begin walking faster. At one point, a twig snaps behind you... ")
                typingInput("\n\n[Press ENTER to continue]")
                typingPrint("\n\n...And then you hear the sound of two large somethings moving through the underbrush behind you. \nYou break into a run, but they're quickly gaining on you. \n\nYou will now roll a 6-sided die. If you roll a 4 or greater, you will escape the serpents and run to your car. \nIf not, you will die.\n\n")
                typingInput("\n\n[Press ENTER to continue]")
                survival_die4 = random.randint(1, 6)
                print("You rolled a:", survival_die4)
                typingInput("\n\n[Press ENTER to continue]")
                if survival_die4 > 3:
                    typingPrint("\n\nYou sidestep away from the two serpents just as they strike, and they crash into each other instead of your flesh. \nYou take this momentary distraction to sprint away as fast as you can.\n\nOver the course of several excruciating minutes, you bound through the muddy forest, stumbling over sticks and stones. \nAt last, you find yourself at the estate's private driveway. Your car sits untouched, a beacon of safety.")
                    typingInput("\n\n[Press ENTER to continue]")
                    typingPrint("\n\nThe drive home is an uneventful two hours, as you cruise through country roads that wind through misty mountains, blanketed by morning sunlight.\nBy the time you make it home, you find that a thick fog has obscured parts of your memory. \n\nYou don't remember what exacttly happened in the mansion, only that you never did find those keepsakes.")
                    typingInput("\n\n[Press ENTER to continue]")
                    if "Mirror Ghost + Grimoire" in user_special_values:
                        typingPrint("\n\nYou push thoughts of the mansion from your mind and return to your uneventful life. \nSoon you forget that the mansion even exists, and then you forget about your late grandfather altogether. \n\nYet, every night, you have vivid nightmares of a strange estate, nestled away in the depths of the woods.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nIt is 11:34 pm. You are standing over your bathroom sink, examining your reflection in the mirror. \nYou try desperately to recall the events of that strange night two weeks ago as you brush your teeth, but nothing comes up. \n\nAll you remember is an all-encompassing feeling of dread.")
                        typingInput("\n\n[Press ENTER to continue]")
                        typingPrint("\n\nYou turn off the sink faucet and flip the bathroom light switch off. \nYou begin to leave the bathroom, when you see something out of the corner of your eye. \n\nThere's a shape in the mirror: in the darkness, you can barely make it out, besides that it is tall and white.")
                        typingInput("\n\n[Press ENTER to continue]")                           
                        typingPrint("\n\nHeart pounding, you flip the light switch back on.\nThrough the mirror, in the far corner of the room, \nyou see a middle--aged woman with flowing white hair that hangs to her feet. \nClasped in her hand is a leatherbound tome. \nShe looks up at you with wild azure eyes. They course with power. \n\n\'I told you we would meet again...\'\n\nSuddenly, she lunges through the mirror and grabs ahold of your shoulders, \ntugging with a strength far greater than her appearence would suggest.\nShe pulls you into the mirror. ")
                        typingInput("\n\n[Press ENTER to continue]")                                                       
                        typingPrint("\n\nFor the first time in your life, you are finally wide awake. \n\nTHE END.")
                    else:
                        typingPrint("\n\nYou push thoughts of the mansion from your mind and return to your uneventful life. \nSoon you forget that the mansion even exists, and then you forget about your late grandfather altogether. \n\nYet, every night, you have vivid nightmares of a strange estate, nestled away in the depths of the woods. \n\nTHE END")
                else:
                    typingPrint("\n\nThe serpents strike simultaneously, their long bronze fangs piercing through skin and bone. Your death is slow and excruciating. \n\nTHE END")
        elif total_value == 0:
            typingPrint("Your fear has caused you to abandon your grandfather's keepsakes. Part of you worries that this may have been a mistake...")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\n\nAs you emerge onto the porch, you feel clawed hands grab onto you from behind and violently wrench you back into the mansion. \nYou try to scream, but your voice is muffled by the howls of the creatures dragging you away from the light.")
            typingInput("\n\n[Press ENTER to continue]")
            typingPrint("\nYou are swiftly pulled deep into the mansion, the entry doors growing smaller with each passing moment. \nThe current of writhing claws is inescapable, carrying you through an endless darkness. \nYou begin to wonder if this is even the mansion anymore. \nIn the distance you can make out the vague, spectral silhoutte of a man, watching you with a look of disappointment. \n\nHe shakes his head, then turns and vanishes into the black. \nThe current carries you, unyielding, to the places beyond.\n\n THE END")

    def ghost_ending():
        typingPrint("\n\nYou feel your soul violently tear away from your body as you die. \nYou now float above, forced to watch as creatures and ghouls emerge from the shadows of the mansion. \nThey circle your body like piranhas, swarming a tasty meal. They ignore your spirit. \nAfter all, you're one of them now. In this moment, you realize that you're not going anywhere. \n\nYou'll be trapped in this mansion for a long, long, long time. \n\n THE END ")

#This is where the game always starts, but your choice here will branch off into a chain linking various functions. This was the first part I wrote. 

    typingPrint("\nYou are trudging along a muddy path through the woods. A torrent of icy rain pelts against your thick coat, \nand you shiver as you stuff your shaking hands into your coat pockets.")
    typingInput("\n\n[Press ENTER to continue]")
    typingPrint("\n\nYour reclusive grandfather bequethed his woodland mansion to you upon his death. \nWhile it was very generous of him, you don't want it. \n\nYou have only been to that house a few times, when you were a child; and it always felt like a place not meant for the living. \nLike there was something there that wanted you gone.")
    typingPrint("\n\nYou feel it even now as you make your way up the winding trail to the estate.")
    typingInput("\n\n[Press ENTER to continue]")
    typingPrint("\n\nThe mansion looms ahead, a rickety old echo of what was once the pinnacle of Victorian grandeur. \nTwo grand columns stand before you, adorned with rusty bronze serpents that coil from weathered base to awning. \nTheir dull ruby eyes shine with sudden hatred as you step onto the threshhold of the porch. \nBetween them lies an elegant maroon doorway. \n\nYou take a deep breath to steel your nerves, then twist the key in the doorknob. The doors whimper open with a pained creak.")
    typingInput("\n\n[Press ENTER to continue]")
    typingPrint("\n\nYou don't plan on staying for long. After all, you're just here to collect some old keepsakes. \nIn your grandfather's will, he mentioned that the family heirlooms are kept in the dining room, his bedroom, and the library.")
    choice1 = int(input("\nWhere will you start? Options: (1) Go to the dining room. (2) Go upstairs. (3) Go to the library. [Enter 1, 2, or 3]: "))
    if choice1 == 1:
        door_slamming_sequence(chosen_zone)
        dining_room()
    elif choice1 == 2:
        chosen_zone = "the upstairs chambers"
        door_slamming_sequence(chosen_zone)
        upstairs()
    elif choice1 == 3:
        chosen_zone = "the library"
        door_slamming_sequence(chosen_zone)
        m_library()
    elif choice1 == 4:
        pass
    else:
        print("Invalid choice.")

    input()


if __name__ == '__main__':
    main() 

for i in range(1000):
    start_game_again = int(input("\n\nThank you for playing! \n\nStart again? Options: (1) Yes. (2) No. \n[Enter 1 or 2]: " ))
    if start_game_again == 1:
        main()
    else:
        print("OK! Have a great rest of your day!")
        input()