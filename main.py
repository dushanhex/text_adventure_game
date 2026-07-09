
import sys
import time

# ---------- Helper functions ----------

def slow_print(text, delay=0.015):
    for char in text:
        print(char, end="", flush=True)
        time.sleep(delay)
    print()

def pause():
    input("\n(press Enter to continue) ")

def show_inventory(inventory):
    if not inventory:
        print("\nInventory: (empty)")
    else:
        print("\nInventory:", ", ".join(inventory))

def ask(prompt, valid_choices):
    while True:
        choice = input(prompt).strip().lower()
        if choice in valid_choices:
            return choice
        print("I don't understand that command. Try again.")


# ---------- Game state ----------

inventory = []
oxygen = 100          # ticks down with certain risky actions
keycard = False
reactor_defused = False


def game_over(message, win=False):
    print("\n" + "=" * 60)
    slow_print(message)
    print("=" * 60)
    if win:
        slow_print("\n*** YOU ESCAPED STATION KEPLER-9. WELL DONE. ***")
    else:
        slow_print("\n*** GAME OVER ***")
    print()
    play_again = ask("Play again? (y/n): ", ["y", "n"])
    if play_again == "y":
        main()
    else:
        slow_print("Thanks for playing. Goodbye, survivor.")
        sys.exit()


# ---------- Rooms ----------

def intro():
    slow_print("You wake up on a cold metal floor. Alarms blare in the distance.")
    slow_print("Emergency lights flash red across the corridor.")
    slow_print("A robotic voice echoes: 'Reactor breach in T-minus 20 minutes.'")
    slow_print("You are in the CREW QUARTERS of Station Kepler-9.")
    pause()
    crew_quarters()


def crew_quarters():
    print("\n--- CREW QUARTERS ---")
    slow_print("A bunk bed, a locker, and a flickering terminal fill the room.")
    slow_print("A door leads east to the CORRIDOR.")
    show_inventory(inventory)

    choice = ask(
        "\nWhat do you do? (locker / terminal / east / inventory): ",
        ["locker", "terminal", "east", "inventory"]
    )

    if choice == "locker":
        if "flashlight" not in inventory:
            slow_print("You open the locker and find a FLASHLIGHT. You take it.")
            inventory.append("flashlight")
        else:
            slow_print("The locker is empty now.")
        crew_quarters()

    elif choice == "terminal":
        slow_print("The terminal flickers on. A log reads:")
        slow_print("'Day 47 - Something is wrong with the reactor core. "
                    "Keycard needed for engineering bay. Check the med bay "
                    "for the access code.'")
        crew_quarters()

    elif choice == "east":
        corridor()

    elif choice == "inventory":
        show_inventory(inventory)
        crew_quarters()


def corridor():
    print("\n--- CORRIDOR ---")
    slow_print("Sparks fly from a broken panel. Three paths branch off:")
    slow_print("NORTH to the MED BAY, SOUTH to the ENGINEERING BAY, "
                "and WEST back to CREW QUARTERS.")
    show_inventory(inventory)

    choice = ask(
        "\nWhere do you go? (north / south / west / inventory): ",
        ["north", "south", "west", "inventory"]
    )

    if choice == "north":
        med_bay()
    elif choice == "south":
        engineering_bay()
    elif choice == "west":
        crew_quarters()
    elif choice == "inventory":
        show_inventory(inventory)
        corridor()


def med_bay():
    global oxygen
    print("\n--- MED BAY ---")
    slow_print("Broken glass crunches under your feet. Medical supplies "
                "are scattered everywhere.")

    if "flashlight" not in inventory:
        slow_print("It's too dark to see anything useful without a light source.")
        slow_print("You stumble around and cut your hand on broken glass. Ouch.")
        oxygen -= 5
        pause()
        corridor()
        return

    slow_print("With your flashlight, you spot a cabinet and a note taped "
               "to the wall reading: 'Access Code: 4471'.")
    if "access code" not in inventory:
        inventory.append("access code")

    choice = ask(
        "\nWhat do you do? (cabinet / south / inventory): ",
        ["cabinet", "south", "inventory"]
    )

    if choice == "cabinet":
        if "medkit" not in inventory:
            slow_print("You find a MEDKIT and take it.")
            inventory.append("medkit")
        else:
            slow_print("The cabinet is already empty.")
        med_bay()
    elif choice == "south":
        corridor()
    elif choice == "inventory":
        show_inventory(inventory)
        med_bay()


def engineering_bay():
    global oxygen, keycard, reactor_defused
    print("\n--- ENGINEERING BAY ---")
    slow_print("The reactor hums ominously behind a reinforced door. "
                "A keypad blinks beside it.")

    if not reactor_defused:
        if "access code" in inventory:
            slow_print("You enter the code: 4471. The door hisses open.")
            slow_print("Inside, you find a KEYCARD on a workbench, and the "
                       "reactor control panel is exposed.")
            if "keycard" not in inventory:
                inventory.append("keycard")
                keycard = True

            choice = ask(
                "\nDo you try to defuse the reactor? (yes / no / north / inventory): ",
                ["yes", "no", "north", "inventory"]
            )

            if choice == "yes":
                if "medkit" in inventory:
                    slow_print("You carefully work the controls. Your steady "
                               "hands (thanks to earlier treatment) help you "
                               "succeed. The reactor stabilizes!")
                    reactor_defused = True
                    pause()
                    escape_pod()
                else:
                    slow_print("Your hand, still injured from the med bay, "
                               "slips! You get shocked and stumble back.")
                    oxygen -= 15
                    slow_print(f"Oxygen level: {oxygen}%")
                    if oxygen <= 0:
                        game_over("You collapse from oxygen deprivation "
                                  "in the engineering bay.")
                    pause()
                    engineering_bay()
            elif choice == "no":
                slow_print("You decide not to risk it yet.")
                corridor()
            elif choice == "north":
                corridor()
            elif choice == "inventory":
                show_inventory(inventory)
                engineering_bay()
        else:
            slow_print("The keypad requires an access code you don't have. "
                       "Maybe somewhere else on the station has a clue.")
            choice = ask("\n(north / inventory): ", ["north", "inventory"])
            if choice == "north":
                corridor()
            else:
                show_inventory(inventory)
                engineering_bay()
    else:
        slow_print("The reactor is stable now. Time to get to the escape pod.")
        pause()
        escape_pod()


def escape_pod():
    print("\n--- ESCAPE POD BAY ---")
    slow_print("With the reactor stabilized, the station's emergency systems "
               "unlock the escape pod bay.")

    if "keycard" in inventory:
        slow_print("You swipe the keycard. The pod door slides open.")
        slow_print("You climb in and launch away from Station Kepler-9 just "
                   "as it drifts into a stable orbit, saved.")
        game_over(
            "The escape pod rockets away from Kepler-9. Through the window, "
            "you watch the station's lights flicker back to life. You made it.",
            win=True
        )
    else:
        slow_print("The pod bay door is locked. You need a keycard to override it.")
        pause()
        engineering_bay()


# ---------- Main ----------

def main():
    global inventory, oxygen, keycard, reactor_defused
    inventory = []
    oxygen = 100
    keycard = False
    reactor_defused = False

    print("=" * 60)
    slow_print("DERELICT: ESCAPE FROM STATION KEPLER-9", delay=0.03)
    print("=" * 60)
    pause()
    intro()


if __name__ == "__main__":
    main()