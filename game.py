import random

# import pyttsx3 # Import the pyttsx3 library

def speak_text(text):
  """Converts text to speech."""
  # try:
  #   engine = pyttsx3.init()
  #   engine.say(text)
  #   engine.runAndWait()
  # except Exception as e:
  #   print(f"Text-to-speech error: {e}") # Handle potential errors
  pass # Placeholder for removed text-to-speech


def apply_upgrade(player_stats, upgrade_type, player_name="Player"):
    """ Applies the chosen upgrade to the player's stats."""
    if upgrade_type.lower() == 'crit rate':
        player_stats['crit_rate'] = min(player_stats['crit_rate'] + 0.03, 0.85) # Cap Crit Rate at 85%
        print(f"{player_name}'s Crit Rate increased by 3% (max 85%)!")
    elif upgrade_type.lower() == 'hp':
        player_stats['max_hp'] += 15 # Changed HP upgrade value
        player_stats['current_hp'] += 15 # Also heal the player when HP is upgraded
        print(f"{player_name}'s Max HP increased by 15!") # Updated print statement
    elif upgrade_type.lower() == 'regen':
        player_stats['regen_chance'] = min(player_stats['regen_chance'] + 0.05, 0.75) # Cap Regen Chance at 75%
        print(f"{player_name}'s Regen chance increased by 5% (max 75%)!")
    elif upgrade_type.lower() == 'damage': # Added new damage upgrade
        player_stats['damage_bonus'] += 2
        print(f"{player_name}'s Damage increased by 2!")
    else:
        print("Invalid upgrade type.")
    return player_stats

# Define bot dialogue based on type
bot_dialogue = {
    "default": {
        "crit_taken": "I ####ING HATE YOU",
        "damage_5": "damn only? LOL",


        # Updated dialogue
        "damage_10": "pathetic",
        "damage_15": "light work no-OWWW- reaction", # Updated dialogue
        "damage_20": "HEY!",
        "damage_25": "#### YOU",
        "heal_large": "L is for loser",
        "roll_1": "BRUH",
        "roll_2": "aw come on",
        "roll_3": "Not so strong now- are you?",
        "roll_4": ["I WARNED YOU", "I CANT STOP WINNING"],
        "roll_5": ["NO MERCY", "you shall DIE!"],
        "death": "NOOO, WHY DID I JUST GET KILLED BY A NOOB, YOU NOOB PLAYER, WHYYYYYYYYYYYYY", # Updated default bot death line
        "win": ["its just a game bro XD", "EZZZZ NOOB LOLLLLL XD GET BETTER TRASH L NOOB L BOZO", "WHY WOULD YOU ROLL A 1, YOU ARE SO ####ING STUPID, like why'd you choose to roll a 1 like with why you so trash?", "ketchup is mid", "touch grass", "I like reading outside under a tree, its so fun and cozy, with the breeze and everything- you should try it ngl"], # Updated default bot win lines
        "parry_roll_1": "useless, just like you", # Added dialogue for Parry roll 1
        "parry_roll_2": "ha loser", # Added dialogue for Parry roll 2
        "parry_roll_3": "so ezzzzzzzz", # Added dialogue for Parry roll 3
        "lunge_miss": "OW THAT HURT" # Added dialogue for Lunge miss
    },
    "jason": {
        "crit_taken": "KIIIIII KIIIIIIIIIIII",
        "damage_5": "ki ki mamamamama",
        "damage_10": "Ki Ki XD",
        "damage_15": "ki ki ma ma",
        "damage_20": "KI KI MA MA >:(",
        "damage_25": "KI KI MA MAAAAAA ):",
        "heal_large": "KI KI MA!", # Changed Jason's heal_large line
        "roll_1": "KI KI?",
        "roll_2": "kiiiii ki ma maaaa ):",
        "roll_3": "Ki ki- MA MA!",
        "roll_4": "ki ki ki ki ma Ma MA MA!", # Assuming a single line for roll 4 for Jason
        "roll_5": "KIIII KII MAAAA MAAAA XD!!!!!!!!", # Assuming a single line for roll 5 for Jason
        "death": "KIIIIIIIIIIIII!",
        "win": "KI KI KI MA -MA, KI KI KI KI MA -MA",
         "parry_roll_1": "Ki?- KI?", # Added dialogue for Jason Parry roll 1
         "parry_roll_2": "kkmMA", # Added dialogue for Jason Parry roll 2
         "parry_roll_3": "KI KI MAA KI KI KI-KI MA", # Added dialogue for Jason Parry roll 3
         "lunge_miss": "KI KI KI KI KI KI KI MA MAAAAAAAA >:(" # Added dialogue for Jason Lunge miss (triggers enraged state)
    },
    "reya13": {
        "crit_taken": "is that all?",
        "damage_5": "weak",
        "damage_10": "pathetic",
        "damage_15": "hey, this kinda tickles",
        "damage_20": "you think you can defeat me?",
        "damage_25": ["a mere scratch", "you're only delaying the inevitable"],
        "heal_large": "L is for loser", # Assuming Reya13 bot has the same heal response
        "deal_damage": "alright, I want a real challenge", # New dialogue for dealing damage
        "deal_crit": "OVERKILLLLLL", # New dialogue for dealing critical damage
        "death": "good game!",
        "win": "gg- it was bound to happen",
         "parry_roll_1": "...", # Added dialogue for Reya13 Parry roll 1
         "parry_roll_2": "block!", # Added dialogue for Reya13 Parry roll 2
         "parry_roll_3": "PARRY+", # Added dialogue for Reya13 Parry roll 3
         "lunge_miss": "it's just a matter of time" # Added dialogue for Reya13 Lunge miss
    },
    "ai": { # Added dialogue for the new AI bot
        "crit_taken": "Analyzing unexpected variable spike...",
        "damage_5": "Minimal data fluctuation detected.",
        "damage_10": "Insignificant deviation from baseline.",
        "damage_15": "Processing minor anomaly.",
        "damage_20": "Warning: System integrity compromised.",
        "damage_25": ["Critical error detected. Recalibrating...", "System overload imminent."],
        "heal_large": "Energy reserves replenished.",
        "deal_damage": "Executing damage algorithm.",
        "deal_crit": "Optimal attack vector achieved. Termination protocol initiated.",
        "death": "System shutting down... Farewell, carbon unit.",
        "win": ["Victory is statistically probable.", "Analysis complete. Outcome: Domination."],
         "parry_roll_1": "Ineffective counter-measure.", # Added dialogue for AI Parry roll 1
         "parry_roll_2": "Damage mitigation successful.", # Added dialogue for AI Parry roll 2
         "parry_roll_3": "Optimal defensive strategy engaged.", # Added dialogue for AI Parry roll 3
         "lunge_miss": "Self-inflicted structural damage sustained." # Added dialogue for AI Lunge miss
    }
}

# Define weapon move sets
weapon_movesets = {
    "default": {
        "1": {"name": "Basic Punch", "damage_range": (3, 15), "roll_range": (1, 5), "cooldown": 0},
        "2": {"name": "Parry", "cooldown": 2, "parry_roll_range": (1, 3)},
        "3": {"name": "Lunge", "damage_range": (5, 25), "roll_range": (1, 5), "cooldown": 3, "miss_chance": 0.20}
    },
    "sword": { # Sword moveset
        "1": {"name": "Slash", "damage": 15, "hit_chance": 0.80, "roll_range": (1, 3), "cooldown": 0}, # Roll for bleeding
        "2": {"name": "Sword Parry", "cooldown": 2, "parry_roll_range": (1, 3)}, # Parry with different effects
        "3": {"name": "Combo", "cooldown": 3, "combo_sequence": [ # Combo sequence
             {"name": "Slash 1", "type": "slash", "damage": 15, "hit_chance": 1.0, "roll_range": (1,3)}, # Initial guaranteed slash
             {"name": "Lunge 1", "type": "lunge", "damage": 10, "hit_chance": 0.80, "self_damage_on_miss": 1}, # First Lunge
             {"name": "Lunge 2", "type": "lunge", "damage": 10, "hit_chance": 0.75, "self_damage_on_miss": 1}, # Second Lunge (3/4 chance) - Corrected from 3/4 to 0.75
             {"name": "Lunge 3", "type": "lunge", "damage": 10, "hit_chance": 0.50, "self_damage_on_miss": 5} # Third Lunge (1/2 chance)
        ]}
    },
    "ultrakill": { # Ultrakill ability
        "name": "Ultrakill",
        "type": "passive", # Indicate it's a passive ability, not a moveset
        "multiplier": 1.3,
        "trigger_turn": 3 # Trigger every 3rd turn
    }
}


def battle(players):
    """Simulates a turn-based battle between players with upgrades and weapons."""
    turn = 1
    jason_enraged = False
    jason_enraged_turns = 0
    # Find Jason bot if present to store base crit rate
    jason_bot = next((player for player in players if player.get('is_bot') and player.get('bot_type') == 'jason'), None)
    jason_base_crit_rate = jason_bot['crit_rate'] if jason_bot else None


    while True:
        active_players = [player for player in players if player['current_hp'] > 0]
        # Check win condition *after* potential player elimination within the turn, not at the very start
        if len(active_players) <= 1 and turn > 1: # Added check for turn > 1 to prevent immediate win
            break # End game if 1 or fewer players remain
        elif len(active_players) <= 1 and turn == 1: # Allow at least one turn to pass
             pass # Continue the loop for the first turn


        # Sort players to maintain turn order (optional, but good for consistency)
        # players.sort(key=lambda x: players.index(x)) # This might not work as expected after players are removed

        for i, player in enumerate(players):
            if player['current_hp'] <= 0:
                continue # Skip defeated players

            print(f"--- Turn {turn} ---")
            print(f"{player['username']}'s turn...")
            print() # Add spacing

            # Apply bleeding damage at the start of the turn
            if player.get('bleeding', 0) > 0:
                bleeding_damage = player.get('bleeding_amount', 0)
                player['current_hp'] -= bleeding_damage
                player['bleeding_duration'] -= 1
                print(f"{player['username']} took {bleeding_damage} bleeding damage!")
                if player['bleeding_duration'] <= 0:
                    player['bleeding'] = 0
                    player['bleeding_amount'] = 0
                    player['bleeding_duration'] = 0
                    print(f"{player['username']}'s bleeding stopped.")


            # Check if the player was defeated by bleeding
            if player['current_hp'] <= 0:
                 print(f"{player['username']} has been defeated by bleeding!")
                 if 'is_bot' in player:
                    target_bot_type = player.get('bot_type', 'default')
                    current_bot_dialogue = bot_dialogue.get(target_bot_type, bot_dialogue["default"])
                    if "death" in current_bot_dialogue:
                         dialogue = current_bot_dialogue['death']
                         print(f"{player['username']} says: {dialogue}")
                         speak_text(dialogue) # Speak bot death dialogue
                 else: # Human player defeated
                    last_words = input(f"{player['username']}, enter your last words: ")
                    if last_words:
                        print(f"{player['username']} says: {last_words}")
                 continue # Skip the rest of the turn for this defeated player


            # Check if the current player is a bot
            is_current_player_bot = 'is_bot' in player and player['is_bot']
            current_bot_type = player.get('bot_type', 'default')
            bot_name_prefix = f"{player['username']} says: " if is_current_player_bot else ""

            # Decrement cooldowns at the start of the player's turn
            if player.get('parry_cooldown', 0) > 0:
                player['parry_cooldown'] -= 1
            if player.get('lunge_cooldown', 0) > 0:
                player['lunge_cooldown'] -= 1
            if player.get('sword_parry_cooldown', 0) > 0: # Decrement Sword Parry cooldown
                player['sword_parry_cooldown'] -= 1
            if player.get('combo_cooldown', 0) > 0: # Decrement Combo cooldown
                player['combo_cooldown'] -= 1
            # Decrement Ultrakill turn counter
            if player.get('ultrakill_turns', 0) > 0:
                player['ultrakill_turns'] -= 1


            # Reset parry state at the start of the player's turn
            player['parrying'] = False
            player['parried_this_turn'] = False # Reset parried this turn flag


            equipped_weapon = player.get('equipped_weapon', 'default')
            current_moveset = weapon_movesets.get(equipped_weapon, weapon_movesets["default"])


            if not is_current_player_bot:
                player_input = input("Press Enter to attack or type a message: ")
                if player_input:
                    print(f"{player['username']} says: {player_input}")

                # Move Selection based on equipped weapon
                print("Available Moves:")
                for move_num, move_info in current_moveset.items():
                    cooldown = player.get(f"{move_info['name'].lower().replace(' ', '_')}_cooldown", 0)
                    status = f" (Cooldown: {cooldown} turns remaining)" if cooldown > 0 else ""
                    print(f"{move_num}. {move_info['name']}{status}")


                chosen_move_key = None
                chosen_move_info = None
                while chosen_move_key is None:
                    move_choice = input(f"Choose your move (1, 2, or 3) or press Enter for Basic Punch: ") # Added option for Enter to default
                    if not move_choice: # Default to Basic Punch if empty
                         chosen_move_key = '1'
                         print("No input received. Automatically choosing Basic Punch.")
                    elif move_choice in current_moveset:
                         chosen_move_info = current_moveset[move_choice]
                         move_name_lower = chosen_move_info['name'].lower().replace(' ', '_')
                         cooldown = player.get(f"{move_name_lower}_cooldown", 0)
                         if cooldown == 0:
                              chosen_move_key = move_choice
                         else:
                              print(f"{chosen_move_info['name']} is on cooldown!")
                    else:
                        print("Invalid move choice. Automatically choosing Basic Punch.") # Default to Basic Punch for invalid input
                        chosen_move_key = '1'


                chosen_move_info = current_moveset[chosen_move_key] # Get move info after determining chosen_move_key
                chosen_move_name = chosen_move_info['name'].lower().replace(' ', '_')


                # Target selection for human players (only if the move requires a target)
                # Assuming Parry moves don't require a target initially
                if chosen_move_name not in ['parry', 'sword_parry']:
                     living_opponents = [p for p in players if p['current_hp'] > 0 and p != player]
                     if not living_opponents:
                         print("No living opponents to target!") # Added message for no targets
                         continue # Skip turn if no opponents

                     print("Choose your target:")
                     for j, opponent in enumerate(living_opponents):
                         print(f"{j + 1}. {opponent['username']}")

                     target_player = None
                     while target_player is None:
                         target_input = input(f"Enter target number (1-{len(living_opponents)}) or press Enter for random: ")
                         if not target_input:
                              target_player = random.choice(living_opponents)
                              print(f"No input received. Randomly choosing target: {target_player['username']}")
                              break # Exit target selection loop after choosing random
                         try:
                             target_choice = int(target_input) - 1
                             if 0 <= target_choice < len(living_opponents):
                                 target_player = living_opponents[target_choice]
                                 break # Exit target selection loop
                             else:
                                 print("Invalid target number.")
                         except ValueError:
                             print("Invalid input. Please enter a number or press Enter.")

                elif chosen_move_name in ['parry', 'sword_parry']:
                     target_player = None # Parry doesn't have a target


            else: # Bot's turn
                print("Bot's turn...") # Indicate bot's turn
                 # Bot target selection (simple: attacks the first living human player, or any living player if no human players left)
                human_opponents = [p for p in players if p['current_hp'] > 0 and p != player and 'is_bot' not in p]
                if human_opponents:
                    target_player = random.choice(human_opponents) # Attack a random human opponent
                else:
                    # If no human opponents, attack any living opponent (should only be other bots in this scenario)
                    living_opponents = [p for p in players if p['current_hp'] > 0 and p != player]
                    if living_opponents:
                        target_player = random.choice(living_opponents)
                    else:
                         continue # No targets left

                # Bot move selection (randomly choose between available moves based on their weapon)
                available_bot_moves_keys = [key for key, move_info in current_moveset.items() if player.get(f"{move_info['name'].lower().replace(' ', '_')}_cooldown", 0) == 0 and move_info['name'] not in ['Parry', 'Sword Parry']] # Bots don't use Parry

                if not available_bot_moves_keys: # If no moves are available (shouldn't happen with Basic Punch always available)
                    chosen_move_key = '1' # Default to Basic Punch if nothing else is available
                else:
                     chosen_move_key = random.choice(available_bot_moves_keys)

                chosen_move_info = current_moveset[chosen_move_key]
                chosen_move_name = chosen_move_info['name'].lower().replace(' ', '_')
                print(f"{player['username']} chose {chosen_move_info['name']}.") # Announce bot's move


            # Execute Move
            damage = 0
            roll = None
            is_crit = False
            parry_roll_result = None # Variable to store parry roll result
            lunge_miss = False # Flag for Lunge miss
            combo_successful = True # Flag for Combo success


            if chosen_move_name == 'basic_punch':
                roll = random.randint(chosen_move_info['roll_range'][0], chosen_move_info['roll_range'][1])
                damage = roll * (chosen_move_info['damage_range'][1] - chosen_move_info['damage_range'][0] + 1) // chosen_move_info['roll_range'][1] + chosen_move_info['damage_range'][0] # Scale damage based on roll
                damage += player.get('damage_bonus', 0)
                # Apply base regen
                # player['current_hp'] = min(player['current_hp'] + 5, player['max_hp'])
                # print(f"{player['username']} regenerated 5 HP (base regen).")


            elif chosen_move_name == 'lunge':
                player['lunge_cooldown'] = chosen_move_info['cooldown']
                # Check for Lunge miss chance
                if random.random() < chosen_move_info['miss_chance']: # 20% chance to miss
                     lunge_miss = True
                     print(f"{player['username']}'s Lunge missed!")
                     # Calculate potential damage for self-infliction
                     roll = random.randint(chosen_move_info['roll_range'][0], chosen_move_info['roll_range'][1])
                     potential_damage = roll * (chosen_move_info['damage_range'][1] - chosen_move_info['damage_range'][0] + 1) // chosen_move_info['roll_range'][1] + chosen_move_info['damage_range'][0]
                     potential_damage += player.get('damage_bonus', 0)
                     self_damage = int(potential_damage / 2) # Half of potential damage
                     player['current_hp'] -= self_damage
                     print(f"{player['username']} took {self_damage} damage from missing the Lunge.")
                     # Trigger bot dialogue for missed Lunge
                     if is_current_player_bot:
                          current_bot_dialogue = bot_dialogue.get(current_bot_type, bot_dialogue["default"])
                          if "lunge_miss" in current_bot_dialogue:
                               dialogue = current_bot_dialogue['lunge_miss']
                               print(f"{bot_name_prefix}{dialogue}")
                               speak_text(dialogue) # Speak Lunge miss dialogue
                          # Jason enraged on missed Lunge
                          if current_bot_type == "jason":
                               jason_enraged = True
                               jason_enraged_turns = 1 # Only enraged for the next turn


                else: # Lunge hits
                     roll = random.randint(chosen_move_info['roll_range'][0], chosen_move_info['roll_range'][1])
                     damage = roll * (chosen_move_info['damage_range'][1] - chosen_move_info['damage_range'][0] + 1) // chosen_move_info['roll_range'][1] + chosen_move_info['damage_range'][0]
                     damage += player.get('damage_bonus', 0)


            elif chosen_move_name == 'parry':
                player['parrying'] = True # Set parry state for the next turn
                player['parry_cooldown'] = chosen_move_info['cooldown']
                print(f"{player['username']} used Parry.")

            elif chosen_move_name == 'slash': # Sword Slash
                 if random.random() < chosen_move_info['hit_chance']: # Check hit chance
                      damage = chosen_move_info['damage'] + player.get('damage_bonus', 0)
                      roll = random.randint(chosen_move_info['roll_range'][0], chosen_move_info['roll_range'][1]) # Roll for bleeding
                      print(f"{player['username']} used Slash and rolled a {roll} for bleeding.")
                      # Apply bleeding effect
                      bleeding_amount = 0
                      bleeding_duration = 0
                      if roll == 1:
                           bleeding_amount = 2
                           bleeding_duration = 3
                      elif roll == 2:
                           bleeding_amount = 3
                           bleeding_duration = 3
                      elif roll == 3:
                           bleeding_amount = 2
                           bleeding_duration = 6

                      if bleeding_amount > 0 and target_player: # Apply bleeding if there's a target
                           target_player['bleeding'] = bleeding_amount
                           target_player['bleeding_amount'] = bleeding_amount # Store bleeding amount
                           target_player['bleeding_duration'] = bleeding_duration
                           print(f"{target_player['username']} is now bleeding for {bleeding_amount} damage per turn for {bleeding_duration} turns.")

                 else:
                      print(f"{player['username']}'s Slash missed!")
                      damage = 0 # No damage on miss


            elif chosen_move_name == 'sword_parry': # Sword Parry
                 player['parrying'] = True # Set parry state for the next turn
                 player['sword_parry_cooldown'] = chosen_move_info['cooldown'] # Assuming 2 turn cooldown like default Parry
                 print(f"{player['username']} used Sword Parry.")


            elif chosen_move_name == 'combo': # Sword Combo
                 player['combo_cooldown'] = chosen_move_info['cooldown'] # Assuming 3 turn cooldown like Lunge
                 print(f"{player['username']} used Combo!")
                 combo_damage = 0
                 combo_rolls = []
                 combo_hit = True

                 # Execute first Slash
                 slash_info = chosen_move_info['combo_sequence'][0]
                 combo_damage += slash_info['damage'] + player.get('damage_bonus', 0)
                 slash_roll = random.randint(slash_info['roll_range'][0], slash_info['roll_range'][1])
                 combo_rolls.append(f"Slash Roll: {slash_roll}")
                 print(f"  - {player['username']} used {slash_info['name']} and rolled {slash_roll}.")
                 # Apply bleeding from initial slash in combo
                 bleeding_amount = 0
                 bleeding_duration = 0
                 if slash_roll == 1:
                      bleeding_amount = 2
                      bleeding_duration = 3
                 elif slash_roll == 2:
                      bleeding_amount = 3
                      bleeding_duration = 3
                 elif slash_roll == 3:
                      bleeding_amount = 2
                      bleeding_duration = 6

                 if bleeding_amount > 0 and target_player: # Apply bleeding if there's a target
                      target_player['bleeding'] = bleeding_amount
                      target_player['bleeding_amount'] = bleeding_amount
                      target_player['bleeding_duration'] = bleeding_duration
                      print(f"  - {target_player['username']} is now bleeding for {bleeding_amount} damage per turn for {bleeding_duration} turns from the Slash.")


                 # Check for next combo stage after initial slash
                 combo_stage_roll = random.randint(1, 2)
                 combo_rolls.append(f"Stage 1 Roll: {combo_stage_roll}")
                 print(f"  - Combo Stage 1 Roll: {combo_stage_roll}")

                 if combo_stage_roll == 2:
                      # Execute first Lunge
                      lunge1_info = chosen_move_info['combo_sequence'][1]
                      if random.random() < lunge1_info['hit_chance']:
                           combo_damage += lunge1_info['damage'] + player.get('damage_bonus', 0)
                           print(f"  - {player['username']} used {lunge1_info['name']} and Hit!")
                           # Check for next combo stage after Lunge 1 hit
                           combo_stage_roll = random.randint(1, 2)
                           combo_rolls.append(f"Stage 2 Roll: {combo_stage_roll}")
                           print(f"  - Combo Stage 2 Roll: {combo_stage_roll}")

                           if combo_stage_roll == 2:
                                # Execute second Lunge
                                lunge2_info = chosen_move_info['combo_sequence'][2]
                                if random.random() < lunge2_info['hit_chance']:
                                     combo_damage += lunge2_info['damage'] + player.get('damage_bonus', 0)
                                     print(f"  - {player['username']} used {lunge2_info['name']} and Hit!")
                                     # Check for next combo stage after Lunge 2 hit
                                     combo_stage_roll = random.randint(1, 2)
                                     combo_rolls.append(f"Stage 3 Roll: {combo_stage_roll}")
                                     print(f"  - Combo Stage 3 Roll: {combo_stage_roll}")

                                     if combo_stage_roll == 2:
                                          # Execute third Lunge
                                          lunge3_info = chosen_move_info['combo_sequence'][3]
                                          if random.random() < lunge3_info['hit_chance']:
                                               combo_damage += lunge3_info['damage'] + player.get('damage_bonus', 0)
                                               print(f"  - {player['username']} used {lunge3_info['name']} and Hit!")
                                          else:
                                               print(f"  - {player['username']}'s {lunge3_info['name']} missed!")
                                               self_damage = lunge3_info['self_damage_on_miss']
                                               player['current_hp'] -= self_damage
                                               print(f"  - {player['username']} took {self_damage} damage from missing.")
                                          # Combo ends after the third Lunge attempt
                                          pass # Combo ends

                                     else: # Roll 1 on Stage 3, Combo ends
                                          print("  - Combo ended.")
                                          pass # Combo ends

                                else: # Lunge 2 missed, Combo ends
                                     print(f"  - {player['username']}'s {lunge2_info['name']} missed!")
                                     self_damage = lunge2_info['self_damage_on_miss']
                                     player['current_hp'] -= self_damage
                                     print(f"  - {player['username']} took {self_damage} damage from missing.")
                                     print("  - Combo ended.")
                                     combo_hit = False # Mark combo as not fully successful

                           else: # Roll 1 on Stage 2, Combo ends
                                print("  - Combo ended.")
                                pass # Combo ends

                      else: # Lunge 1 missed, Combo ends
                           print(f"  - {player['username']}'s {lunge1_info['name']} missed!")
                           self_damage = lunge1_info['self_damage_on_miss']
                           player['current_hp'] -= self_damage
                           print(f"  - {player['username']} took {self_damage} damage from missing.")
                           print("  - Combo ended.")
                           combo_hit = False # Mark combo as not fully successful

                 else: # Roll 1 on Stage 1, Combo ends after initial Slash
                      print("  - Combo ended.")
                      combo_hit = False # Mark combo as not fully successful


                 damage = combo_damage # Total damage from the combo
                 roll = None # No single roll for the entire combo
                 is_crit = False # Crit is handled per hit if needed, but not for the total combo damage here


            # Apply base regen (moved to after move selection to apply regardless of move)
            player['current_hp'] = min(player['current_hp'] + 5, player['max_hp'])
            print(f"{player['username']} regenerated 5 HP (base regen).")


            # Critical hit chance (only for moves with rolls and if not a miss and not Combo)
            if chosen_move_name not in ['combo', 'parry', 'sword_parry'] and roll is not None and not lunge_miss and random.random() < player['crit_rate']:
                damage *= 2
                is_crit = True
                print(f"{player['username']} Critical Hit!")

            # Apply Ultrakill damage multiplier if active and on trigger turn
            if player.get('equipped_weapon') == 'ultrakill' and player.get('ultrakill_turns', 0) == 0 and chosen_move_name not in ['parry', 'sword_parry']:
                 ultrakill_multiplier = weapon_movesets['ultrakill']['multiplier']
                 damage *= ultrakill_multiplier
                 print(f"{player['username']}'s Ultrakill activated! Damage multiplied by {ultrakill_multiplier}!")
                 player['ultrakill_turns'] = weapon_movesets['ultrakill']['trigger_turn'] # Reset counter


            # Reya13 specific mechanics (only if the current player is Reya13 bot)
            if is_current_player_bot and current_bot_type == "reya13":
                 # Only apply Reya13 damage if it's an attack move and didn't miss and isn't a Combo
                 if chosen_move_name in ['basic_punch', 'lunge', 'slash'] and not lunge_miss:
                      damage = player['damage'] # Reya13 deals its fixed damage
                      # Reya13 dialogue when dealing damage/crit
                      current_bot_dialogue = bot_dialogue.get("reya13", bot_dialogue["default"])
                      if is_crit and "deal_crit" in current_bot_dialogue:
                           dialogue = current_bot_dialogue['deal_crit']
                           print(f"{bot_name_prefix}{dialogue}")
                           speak_text(dialogue) # Speak Reya13 crit dialogue
                      elif "deal_damage" in current_bot_dialogue:
                           dialogue = current_bot_dialogue['deal_damage']
                           print(f"{bot_name_prefix}{dialogue}")
                           speak_text(dialogue) # Speak Reya13 damage dialogue


            # Jason specific mechanics (only if the current player is Jason bot)
            if is_current_player_bot and current_bot_type == "jason":
                 # Only apply Jason multiplier if it's an attack move and didn't miss and isn't a Combo
                 if chosen_move_name in ['basic_punch', 'lunge', 'slash'] and not lunge_miss:
                      current_bot_dialogue = bot_dialogue.get(current_bot_type, bot_dialogue["default"]) # Get dialogue based on bot_type, default if not found

                      # Jason's base damage multiplier
                      # Damage is already calculated, apply multiplier
                      damage *= 1.5


                      # Jason enraged state (triggered by missed Lunge, handled above)
                      # Enraged damage multiplier
                      if jason_enraged_turns > 0:
                          damage *= 1.3
                          jason_enraged_turns -= 1
                          if jason_enraged_turns == 0:
                              # Need to find the original crit rate for Jason. This is tricky with multiple players.
                              # For now, assuming the bot is always the last player in a 1-player game
                              if len(players) == 2 and players[1].get('is_bot') and players[1].get('bot_type') == 'jason':
                                   player['crit_rate'] = jason_base_crit_rate # Reset crit rate after enraged state
                              print("Jason is no longer enraged.")


            # Additional Regen chance (only if the move was not Parry or Sword Parry)
            healed_amount = 0
            if chosen_move_name not in ['parry', 'sword_parry'] and random.random() < player['regen_chance']:
                heal = 15
                player['current_hp'] = min(player['current_hp'] + heal, player['max_hp'])
                healed_amount = heal
                print(f"{player['username']} regenerated an additional {heal} HP!")
            elif chosen_move_name in ['parry', 'sword_parry']: # If Parry or Sword Parry was used, no additional regen this turn
                healed_amount = 0


            # Apply damage to target and check for Parry reflection (only if it's an attacking move and didn't miss)
            if target_player and chosen_move_name in ['basic_punch', 'lunge', 'slash', 'combo'] and not lunge_miss:
                 # Check if target is parrying *before* applying damage
                 if target_player.get('parrying', False):
                      parry_roll_result = random.randint(1, 3) # Roll for Parry effect based on weapon - assuming Sword Parry always rolls 1-3
                      target_player['parrying'] = False # Reset parry state after being hit
                      target_player['parried_this_turn'] = True # Set parried this turn flag

                      print(f"{target_player['username']} is parrying and rolled a {parry_roll_result}!")
                      # Bot dialogue for Parry rolls (regardless of weapon)
                      if 'is_bot' in target_player:
                           target_bot_type = target_player.get('bot_type', 'default')
                           current_bot_dialogue = bot_dialogue.get(target_bot_type, bot_dialogue["default"])
                           if parry_roll_result == 1 and "parry_roll_1" in current_bot_dialogue:
                                dialogue = current_bot_dialogue['parry_roll_1']
                                print(f"{target_player['username']} says: {dialogue}")
                                speak_text(dialogue) # Speak Parry roll 1 dialogue
                           elif parry_roll_result == 2 and "parry_roll_2" in current_bot_dialogue:
                                dialogue = current_bot_dialogue['parry_roll_2']
                                print(f"{target_player['username']} says: {dialogue}")
                                speak_text(dialogue) # Speak Parry roll 2 dialogue
                           elif parry_roll_result == 3 and "parry_roll_3" in current_bot_dialogue:
                                dialogue = current_bot_dialogue['parry_roll_3']
                                print(f"{target_player['username']} says: {dialogue}")
                                speak_text(dialogue) # Speak Parry roll 3 dialogue


                      if target_player.get('equipped_weapon', 'default') == 'default': # Default Parry
                           if parry_roll_result == 1:
                                print(f"{target_player['username']}'s parry was ineffective, but they took 1 less damage.")
                                target_player['current_hp'] -= (damage - 1) # Reduce damage taken by 1

                           elif parry_roll_result == 2:
                                reflected_damage = int(damage * 0.30) # 30% reflection (integer damage)
                                print(f"{target_player['username']} parried and reflected {reflected_damage} damage!")
                                target_player['current_hp'] -= damage # Target still takes full damage
                                player['current_hp'] -= reflected_damage # Attacker takes reflected damage

                           elif parry_roll_result == 3:
                                reflected_damage = int(damage * 0.60) # 60% reflection (integer damage)
                                print(f"{target_player['username']} parried and reflected {reflected_damage} damage!")
                                target_player['current_hp'] -= damage # Target still takes full damage
                                player['current_hp'] -= reflected_damage # Attacker takes reflected damage

                      elif target_player.get('equipped_weapon') == 'sword': # Sword Parry
                           if parry_roll_result == 1:
                                blocked_damage = int(damage * 0.50) # Block 50%
                                print(f"{target_player['username']}'s Sword Parry blocked {blocked_damage} damage.")
                                target_player['current_hp'] -= (damage - blocked_damage) # Take remaining damage
                                # No reflection damage to attacker

                           elif parry_roll_result == 2:
                                print(f"{target_player['username']}'s Sword Parry blocked all damage!")
                                # Take 0 damage

                           elif parry_roll_result == 3:
                                blocked_damage = int(damage * 0.50) # Block 50%
                                print(f"{target_player['username']}'s Sword Parry blocked {blocked_damage} damage and counter-attacked!")
                                target_player['current_hp'] -= (damage - blocked_damage) # Take remaining damage
                                # Perform a Basic Slash counter-attack
                                slash_damage = weapon_movesets['sword']['1']['damage'] + target_player.get('damage_bonus', 0)
                                print(f"  - {target_player['username']} counter-attacked for {slash_damage} damage!")
                                player['current_hp'] -= slash_damage # Attacker takes counter-attack damage
                                # No bleeding from counter-attack slash for simplicity unless specified


                 else: # If target is not parrying, just apply damage
                     target_player['current_hp'] -= damage


                 # Print damage dealt (excluding self-damage from miss)
                 if chosen_move_name != 'combo' and roll is not None: # Print roll for non-combo moves with rolls
                      print(f"{player['username']} rolled {roll} and dealt {int(damage)} damage to {target_player['username']}.") # Cast to int for display
                 elif chosen_move_name != 'combo' and roll is None: # Print damage for fixed damage moves (like Reya13 or test)
                      print(f"{player['username']} dealt {int(damage)} damage to {target_player['username']}.") # Cast to int for display
                 elif chosen_move_name == 'combo':
                      print(f"{player['username']} dealt a total of {int(damage)} damage with the Combo.")


            # Display all players' HP after the attack
            hp_display = ", ".join([f"{p['username']} HP: {p['current_hp']}" for p in players])
            print(hp_display)

            # Bot responses to damage taken (only if the target is a bot and wasn't parrying effectively)
            # Need to adjust this to handle Sword Parry dialogue as well
            if target_player and 'is_bot' in target_player and target_player['current_hp'] > 0: # Added check if target is still alive
                 target_bot_type = target_player.get('bot_type', 'default')
                 current_bot_dialogue = bot_dialogue.get(target_bot_type, bot_dialogue["default"]) # Get dialogue based on bot_type, default if not found
                 target_bot_name_prefix = f"{target_player['username']} says: "

                 # Dialogue based on damage taken (only if not parrying effectively and hit)
                 # Check if the attack hit a parry (default or sword)
                 hit_parry = target_player.get('parried_this_turn', False) # This flag is set when a parry is successfully hit

                 if not hit_parry: # Only trigger standard damage taken dialogue if not parried
                     # Convert damage to integer for range checks
                     int_damage = int(damage)
                     if is_crit and "crit_taken" in current_bot_dialogue:
                          dialogue = current_bot_dialogue['crit_taken']
                          print(f"{target_bot_name_prefix}{dialogue}")
                          speak_text(dialogue) # Speak crit taken dialogue
                     elif 1 <= int_damage <= 5 and "damage_5" in current_bot_dialogue:
                          dialogue = current_bot_dialogue['damage_5']
                          print(f"{target_bot_name_prefix}{dialogue}")
                          speak_text(dialogue) # Speak damage 5 dialogue
                     elif 6 <= int_damage <= 10 and "damage_10" in current_bot_dialogue:
                          dialogue = current_bot_dialogue['damage_10']
                          print(f"{target_bot_name_prefix}{dialogue}")
                          speak_text(dialogue) # Speak damage 10 dialogue
                     elif 11 <= int_damage <= 15 and "damage_15" in current_bot_dialogue:
                          dialogue = current_bot_dialogue['damage_15']
                          print(f"{target_bot_name_prefix}{dialogue}")
                          speak_text(dialogue) # Speak damage 15 dialogue
                     elif 16 <= int_damage <= 20 and "damage_20" in current_bot_dialogue:
                          dialogue = current_bot_dialogue['damage_20']
                          print(f"{target_bot_name_prefix}{dialogue}")
                          speak_text(dialogue) # Speak damage 20 dialogue
                     elif 21 <= int_damage <= 30 and "damage_25" in current_bot_dialogue: # Updated range and kept key name
                          damage_25_dialogue = current_bot_dialogue['damage_25']
                          if isinstance(damage_25_dialogue, list):
                               dialogue = random.choice(damage_25_dialogue)
                               print(f"{target_bot_name_prefix}{dialogue}")
                               speak_text(dialogue) # Speak random damage 25 dialogue
                          else:
                               dialogue = damage_25_dialogue
                               print(f"{target_bot_name_prefix}{dialogue}")
                               speak_text(dialogue) # Speak damage 25 dialogue


            # Bot responses to rolls (only if the current player is a bot and not Reya13 and move had a roll and not a miss or combo)
            if is_current_player_bot and current_bot_type != "reya13" and roll is not None and not lunge_miss and chosen_move_name not in ['combo', 'parry', 'sword_parry']: # Only trigger roll dialogue if not a Lunge miss or Combo or Parry
                 current_bot_dialogue = bot_dialogue.get(current_bot_type, bot_dialogue["default"]) # Get dialogue based on bot_type, default if not found
                 if roll == 1 and "roll_1" in current_bot_dialogue:
                     dialogue = current_bot_dialogue['roll_1']
                     print(f"{bot_name_prefix}{dialogue}")
                     speak_text(dialogue) # Speak roll 1 dialogue
                 elif roll == 2 and "roll_2" in current_bot_dialogue:
                     dialogue = current_bot_dialogue['roll_2']
                     print(f"{bot_name_prefix}{dialogue}")
                     speak_text(dialogue) # Speak roll 2 dialogue
                 elif roll == 3 and "roll_3" in current_bot_dialogue:
                     dialogue = current_bot_dialogue['roll_3']
                     print(f"{bot_name_prefix}{dialogue}")
                     speak_text(dialogue) # Speak roll 3 dialogue
                 elif roll == 4 and "roll_4" in current_bot_dialogue:
                     roll_4_dialogue = current_bot_dialogue['roll_4']
                     if isinstance(roll_4_dialogue, list):
                         dialogue = random.choice(roll_4_dialogue)
                         print(f"{bot_name_prefix}{dialogue}")
                         speak_text(dialogue) # Speak random roll 4 dialogue
                     else:
                         dialogue = roll_4_dialogue
                         print(f"{bot_name_prefix}{dialogue}")
                         speak_text(dialogue) # Speak roll 4 dialogue
                 elif roll == 5 and "roll_5" in current_bot_dialogue:
                     roll_5_dialogue = current_bot_dialogue['roll_5']
                     if isinstance(roll_5_dialogue, list):
                         dialogue = random.choice(roll_5_dialogue)
                         print(f"{bot_name_prefix}{dialogue}")
                         speak_text(dialogue) # Speak random roll 5 dialogue
                     else:
                         dialogue = roll_5_dialogue
                         print(f"{bot_name_prefix}{dialogue}")
                         speak_text(dialogue) # Speak roll 5 dialogue

            print() # Add spacing

            # Check if any players were defeated after the attack and reflection
            # Filter out players who were already defeated in previous turns of this battle
            defeated_players_this_turn = [p for p in players if p['current_hp'] <= 0 and not p.get('is_defeated_in_battle', False)]

            for defeated_player in defeated_players_this_turn:
                 print(f"{defeated_player['username']} has been defeated!")
                 defeated_player['is_defeated_in_battle'] = True # Mark as defeated in this battle
                 if 'is_bot' in defeated_player:
                    target_bot_type = defeated_player.get('bot_type', 'default')
                    current_bot_dialogue = bot_dialogue.get(target_bot_type, bot_dialogue["default"])
                    if "death" in current_bot_dialogue:
                         dialogue = current_bot_dialogue['death']
                         print(f"{defeated_player['username']} says: {dialogue}")
                         speak_text(dialogue) # Speak bot death dialogue
                 else: # Human player defeated
                    last_words = input(f"{defeated_player['username']}, enter your last words: ")
                    if last_words:
                        print(f"{defeated_player['username']} says: {last_words}")


        turn += 1 # Increment turn after all active players have taken a turn

    # Determine the winner for the battle
    winner = None
    active_players = [player for player in players if player['current_hp'] > 0]
    if len(active_players) == 1:
        winner = active_players[0]


    print("--- Battle Over ---") # Changed from Game Over to Battle Over
    if winner:
        print(f"Winner of the battle: {winner['username']}")
        # Increment win count for human players
        if 'is_bot' not in winner:
            winner['wins'] = winner.get('wins', 0) + 1
            print(f"{winner['username']} now has {winner['wins']} wins.")
            # Check for weapon/ability unlock
            if winner['wins'] > 0 and winner['wins'] % 5 == 0:
                 print(f"Congratulations {winner['username']}! You reached {winner['wins']} wins and can choose a new weapon or ability!")
                 # Present weapon/ability options
                 print("Available options:")
                 print("1. Sword (Replaces current moveset)")
                 print("2. Ultrakill (Passive ability)") # Added Ultrakill option
                 print("3. Skip (Choose a regular upgrade instead)")

                 while True:
                      choice = input("Enter your choice (1, 2, or 3): ") # Updated prompt
                      if choice == '1':
                           winner['equipped_weapon'] = 'sword'
                           # Remove ultrakill if they had it
                           if winner.get('equipped_weapon') == 'ultrakill':
                                winner['equipped_weapon'] = 'default' # Or set to default moveset if Ultrakill isn't a moveset replacement
                                winner['ultrakill_turns'] = 0 # Reset ultrakill counter
                           print(f"{winner['username']} equipped the Sword!")
                           # Reset move cooldowns when changing weapon
                           winner['parry_cooldown'] = 0
                           winner['lunge_cooldown'] = 0
                           winner['sword_parry_cooldown'] = 0
                           winner['combo_cooldown'] = 0
                           break
                      elif choice == '2': # Handle Ultrakill selection
                           winner['equipped_weapon'] = 'ultrakill'
                           winner['ultrakill_turns'] = weapon_movesets['ultrakill']['trigger_turn'] # Initialize ultrakill counter
                           # Remove sword if they had it
                           if winner.get('equipped_weapon') == 'sword':
                                 winner['equipped_weapon'] = 'default' # Or set to default moveset
                                 winner['sword_parry_cooldown'] = 0
                                 winner['combo_cooldown'] = 0
                           print(f"{winner['username']} gained the Ultrakill ability!")
                           break
                      elif choice == '3': # Handle Skip option
                           print(f"{winner['username']} chose to skip weapon/ability selection.")
                           # Proceed to regular upgrade selection below
                           break
                      else:
                           print("Invalid choice. Please enter 1, 2, or 3.") # Updated prompt

        # Apply random upgrade to bot winner
        if 'is_bot' in winner and winner['is_bot']:
             available_upgrades = ['Crit Rate', 'HP', 'Regen', 'Damage']
             chosen_upgrade = random.choice(available_upgrades)
             print(f"{winner['username']} received a random upgrade: {chosen_upgrade}!")
             winner = apply_upgrade(winner, chosen_upgrade, player_name=winner['username'])


        # Print bot win line if bot won the battle
        if 'is_bot' in winner and winner['is_bot']:
            current_bot_dialogue = bot_dialogue.get(winner.get('bot_type', 'default'), bot_dialogue["default"])
            if "win" in current_bot_dialogue:
                win_dialogue = current_bot_dialogue["win"]
                if isinstance(win_dialogue, list):
                    dialogue = random.choice(win_dialogue)
                    print(f"{winner['username']} says: {dialogue}")
                    speak_text(dialogue) # Speak random win dialogue
                else:
                    dialogue = win_dialogue
                    print(f"{winner['username']} says: {dialogue}")
                    speak_text(dialogue) # Speak win dialogue

    else:
        print("The battle ended in a draw!")


    print() # Add spacing

    # If the winner was a human player and they chose to Skip, offer regular upgrade
    if winner and 'is_bot' not in winner and winner.get('equipped_weapon') not in ['sword', 'ultrakill']: # Check if human winner and didn't choose sword or ultrakill
         available_upgrades = ['Crit Rate', 'HP', 'Regen', 'Damage'] # Added Damage to available upgrades
         print(f"{winner['username']}, choose an upgrade:")
         upgrade_choice = input(f"Enter {available_upgrades} or press Enter for a random upgrade: ")
         if not upgrade_choice:
             upgrade_choice = random.choice(available_upgrades)
             print(f"No input received. Randomly choosing: {upgrade_choice}")
         winner = apply_upgrade(winner, upgrade_choice, player_name=winner['username'])


    # Heal surviving players to max HP for the next round and reset defeated players and battle-specific flags
    for player in players:
         if player['current_hp'] > 0:
             player['current_hp'] = player['max_hp']
             # Reset cooldowns for surviving players for the next round (weapon specific cooldowns handled below)
             player['parrying'] = False # Reset parry state
             player['parried_this_turn'] = False # Reset parried this turn flag
         else:
             # Reset defeated players for a new game (optional, depending on game mode)
             player['current_hp'] = player['max_hp'] # Reset HP for next potential game
             # player['max_hp'] = 100 # Reset base stats if needed for new game
             # Reset cooldowns for defeated players too if they can rejoin
             player['parry_cooldown'] = 0 # Reset default parry cooldown
             player['lunge_cooldown'] = 0 # Reset default lunge cooldown
             player['parrying'] = False # Reset parry state
             player['parried_this_turn'] = False # Reset parried this turn flag


         # Reset bleeding and defeated in battle flag for all players for the next battle
         player['bleeding'] = 0
         player['bleeding_amount'] = 0
         player['bleeding_duration'] = 0
         player['is_defeated_in_battle'] = False # Reset battle defeat flag


         # Reset weapon-specific cooldowns for all players for the next battle
         # These should only be reset if the player *kept* the weapon, but for simplicity, resetting all now
         player['sword_parry_cooldown'] = 0
         player['combo_cooldown'] = 0
         # Reset ultrakill turns for the next battle
         if player.get('equipped_weapon') == 'ultrakill':
             player['ultrakill_turns'] = weapon_movesets['ultrakill']['trigger_turn']


    print("\n--- Updated Player Stats ---") # Updated header
    for player in players:
         print(f"{player['username']} Stats:", player)
    print("\n--- Starting New Round ---")
    for player in players:
         print(f"{player['username']} HP: {player['current_hp']}")
    print("-" * 20)


# Initial setup
while True:
    num_players_input = input("Enter the number of players (1-4) or type 'Jason' or 'Reya13' or 'AI' to fight a special bot: ") # Added 'AI'
    if num_players_input.lower() == 'jason':
        num_players = 1 # Treat as 1 player for game logic
        bot_type = "jason"
        is_bot_battle = True # Indicate it's a bot battle
        break
    elif num_players_input.lower() == 'reya13':
        num_players = 1 # Treat as 1 player for game logic
        bot_type = "reya13"
        is_bot_battle = True # Indicate it's a bot battle
        break
    elif num_players_input.lower() == 'ai': # Added condition for AI bot
        num_players = 1 # Treat as 1 player for game logic
        bot_type = "ai"
        is_bot_battle = True # Indicate it's a bot battle
        break
    try:
        num_players = int(num_players_input)
        if 1 <= num_players <= 4:
            bot_type = "default" # Assuming default bot type for multi-player human games
            is_bot_battle = num_players == 1 # It's a bot battle if num_players is 1 and not a special bot
            break
        else:
            print("Please enter a number between 1 and 4 or 'Jason' or 'Reya13' or 'AI'.") # Updated prompt
    except ValueError:
        print("Invalid input. Please enter a number between 1 and 4 or 'Jason' or 'Reya13' or 'AI'.") # Updated prompt


players = []
# Add human players and check for "test" username
if num_players >= 1 and num_players <= 4 and not is_bot_battle: # Only add human players if it's not a 1-player bot battle selected by name
    for i in range(num_players):
        while True:
            username = input(f"Enter 4-letter username for Player {i+1}: ")
            if len(username) == 4 and username.isalpha():
                # Check for the "test" username and set Reya13 stats
                if username.lower() == 'test':
                     players.append({'username': username, 'max_hp': 1000, 'current_hp': 1000, 'crit_rate': 0.05, 'regen_chance': 0.0, 'damage_bonus': 0, 'fixed_damage': 200, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0}) # Set Reya13 stats for test user and add cooldowns/parry state/weapon/wins and ultrakill_turns
                     print("Special 'test' mode activated (Reya13 stats)!")
                else:
                    players.append({'username': username, 'max_hp': 100, 'current_hp': 100, 'crit_rate': 0.05, 'regen_chance': 0.0, 'damage_bonus': 0, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0}) # Added damage_bonus and cooldowns/parry state/weapon/wins and ultrakill_turns
                break
            else:
                print("Username must be 4 letters long and contain only letters.")

# Add bot player if it's a 1-player bot game
if is_bot_battle: # Use the is_bot_battle flag to add the bot
     # Add the single human player for a 1-player bot game
     while True:
        username = input(f"Enter 4-letter username for Player 1: ")
        if len(username) == 4 and username.isalpha():
            # Check for the "test" username and set Reya13 stats
            if username.lower() == 'test':
                 players.append({'username': username, 'max_hp': 1000, 'current_hp': 1000, 'crit_rate': 0.05, 'regen_chance': 0.0, 'damage_bonus': 0, 'fixed_damage': 200, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0}) # Set Reya13 stats for test user and add cooldowns/parry state/weapon/wins and ultrakill_turns
                 print("Special 'test' mode activated (Reya13 stats)!")
            else:
                players.append({'username': username, 'max_hp': 100, 'current_hp': 100, 'crit_rate': 0.05, 'regen_chance': 0.0, 'damage_bonus': 0, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0}) # Added damage_bonus and cooldowns/parry state/weapon/wins and ultrakill_turns
            break
        else:
            print("Username must be 4 letters long and contain only letters.")

     if bot_type == "jason":
         bot_player = {'username': 'Jason', 'max_hp': 100, 'current_hp': 100, 'crit_rate': 0.05, 'regen_chance': 0.0, 'is_bot': True, 'bot_type': bot_type, 'damage_bonus': 0, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0} # Added cooldowns/parry state/weapon/wins for bots and ultrakill_turns
     elif bot_type == "reya13":
         bot_player = {'username': 'Reya13', 'max_hp': 1000, 'current_hp': 1000, 'crit_rate': 0.05, 'regen_chance': 0.0, 'is_bot': True, 'bot_type': bot_type, 'damage': 200, 'damage_bonus': 0, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0} # Added cooldowns/parry state/weapon/wins for bots and ultrakill_turns
     elif bot_type == "ai": # Added AI bot initialization
          bot_player = {'username': 'AI', 'max_hp': 120, 'current_hp': 120, 'crit_rate': 0.25, 'regen_chance': 0.0, 'is_bot': True, 'bot_type': bot_type, 'damage_bonus': -2, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0} # Updated AI stats and added cooldowns/parry state/weapon/wins and ultrakill_turns
     else: # Default bot (shouldn't happen with current input logic, but as a fallback)
         bot_player = {'username': 'BOT', 'max_hp': 100, 'current_hp': 100, 'crit_rate': 0.05, 'regen_chance': 0.0, 'is_bot': True, 'bot_type': bot_type, 'damage_bonus': 0, 'parry_cooldown': 0, 'lunge_cooldown': 0, 'parrying': False, 'equipped_weapon': 'default', 'wins': 0, 'sword_parry_cooldown': 0, 'combo_cooldown': 0, 'ultrakill_turns': 0} # Added cooldowns/parry state/weapon/wins for bots and ultrakill_turns
     players.append(bot_player)


while True:
    # Start a new battle (Pass the entire players list)
    # The battle function now determines bot presence and type from the players list
    battle(players)


    # Check if there is a winner for the entire game (only one player left)
    surviving_players = [player for player in players if player['current_hp'] > 0]
    if len(surviving_players) <= 1:
        print("\n--- Tournament Over ---")
        if len(surviving_players) == 1:
            grand_winner = surviving_players[0]
            print(f"The ultimate winner is: {grand_winner['username']}")
            # Print bot win line if bot won the tournament
            if 'is_bot' in grand_winner and grand_winner['is_bot']:
                current_bot_dialogue = bot_dialogue.get(grand_winner.get('bot_type', 'default'), bot_dialogue["default"])
                if "win" in current_bot_dialogue:
                     win_dialogue = current_bot_dialogue["win"]
                     if isinstance(win_dialogue, list):
                         dialogue = random.choice(win_dialogue)
                         print(f"{grand_winner['username']} says: {dialogue}")
                         speak_text(dialogue) # Speak random win dialogue
                     else:
                         dialogue = win_dialogue
                         print(f"{grand_winner['username']} says: {dialogue}")
                         speak_text(dialogue) # Speak win dialogue

        else:
            print("The game ended in a draw.")

        break # End the main game loop