running = True
import time
import os
from colorama import init, Fore, Back, Style
def cprint(text, color=Fore.LIGHTBLACK_EX):
    print(Style.BRIGHT + color + text)
init(autoreset=True)
cprint("")
cprint("Hello! Welcome to the Distance to TV size calculator")
time.sleep(0.6)
while running == True:
    time.sleep(1.4)
    os.system("cls" if os.name == "nt" else "clear")
    cprint("")
    cprint("Pick an option:")
    cprint("1) Find the best distance from TV size")
    cprint("2) Find the best TV size from distance")
    option = input("")

    if option == "1":
        cprint("")
        cprint("Please select TV resolution")
        cprint("1) 1080p")
        cprint("2) 1440p")
        cprint("3) 4K")
        cprint("4) 8k")
        resolution = input("")
        
        if resolution == "1":
            cprint("")
            cprint("Please enter TV size in inches")
            TVsize = input("")
            if TVsize.isdigit():
                TVsize = float(TVsize)
                cprint("")
                BestDistance_inches = TVsize * 1.6
                BestDistance_feet = int(BestDistance_inches//12)
                LeftoverInches = BestDistance_inches % 12
                cprint("Your best distance is "+ str(BestDistance_feet)+" feet and " + str(round(LeftoverInches))+ " inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")


        elif resolution == "2":
            cprint("")
            cprint("Please enter TV size in inches")
            TVsize = input("")
            if TVsize.isdigit():
                TVsize = float(TVsize)
                cprint("")
                BestDistance_inches = TVsize * 1.6
                BestDistance_feet = int(BestDistance_inches//12)
                LeftoverInches = BestDistance_inches % 12
                cprint("Your best distance is "+ str(BestDistance_feet)+" feet and " + str(round(LeftoverInches))+ " inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")

        elif resolution == "3":
            cprint("")
            cprint("Please enter TV size in inches")
            TVsize = input("")
            if TVsize.isdigit():
                TVsize = float(TVsize)
                cprint("")
                BestDistance_inches = TVsize * 1.6
                BestDistance_feet = int(BestDistance_inches//12)
                LeftoverInches = BestDistance_inches % 12
                cprint("Your best distance is "+ str(BestDistance_feet)+" feet and " + str(round(LeftoverInches))+ " inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")

        elif resolution == "4":
            cprint("")
            cprint("Please enter TV size in inches")
            TVsize = input("")
            if TVsize.isdigit():
                TVsize = float(TVsize)
                cprint("")
                BestDistance_inches = TVsize * 1.6
                BestDistance_feet = int(BestDistance_inches//12)
                LeftoverInches = BestDistance_inches % 12
                cprint("Your best distance is "+ str(BestDistance_feet)+" feet and " + str(round(LeftoverInches))+ " inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint(Fore.RED + "Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")

    elif option == "2":
        cprint("")
        cprint("Please select TV resolution")
        cprint("1) 1080p")
        cprint("2) 1440p")
        cprint("3) 4K")
        cprint("4) 8k")
        resolution = input("")

        if resolution == "1":
            cprint("")
            cprint("Please enter distance to tv in inches")
            distance = input("")
            if distance.isdigit():
                distance = float(distance)
                cprint("")
                BestTvsize = distance / 1.6
                cprint("Your best Tv size is "+ str(round(BestTvsize))+" inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")

        elif resolution == "2":
            cprint("")
            cprint("Please enter distance to tv in inches")
            distance = input("")
            if distance.isdigit():
                distance = float(distance)
                cprint("")
                BestTvsize = distance / 1.4
                cprint("Your best Tv size is "+ str(round(BestTvsize))+" inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")
        elif resolution == "3":
            cprint("")
            cprint("Please enter distance to tv in inches")
            distance = input("")
            if distance.isdigit():
                distance = float(distance)
                cprint("")
                BestTvsize = distance / 1.2
                cprint("Your best Tv size is "+ str(round(BestTvsize))+" inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")

        elif resolution == "4":
            cprint("")
            cprint("Please enter distance to tv in inches")
            distance = input("")
            if distance.isdigit():
                distance = float(distance)
                cprint("")
                BestTvsize = distance / 0.8
                cprint("Your best Tv size is "+ str(round(BestTvsize))+" inches!")
                cprint("")
                cprint("Do you want to do another calculation?")
                cprint("1) yes")
                cprint("2) no")
                run = input("")
                if run.isdigit():
                    run = float(run)

                    if run == 1:
                        cprint("")
                    elif run == 2:
                        running = False
                        cprint("Thanks for using the calculator!")
                else:
                    cprint(Fore.RED + "Invalid response, Try again")

            else:
                cprint(Fore.RED + "Invalid response, Try again")

        else:
            cprint(Fore.RED + "Invalid response, Try again")

    else:
        cprint(Fore.RED + "Invalid response, Try again")
