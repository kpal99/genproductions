import os
import sys


def main():
    # make list of parameters
    mass_list = [1000]
    decay_percent = [10, 30, 100, 300]

    refFolder = 'TprimeBToTH_LH_M1000_decay10'

    folder_type = [ '_sch' ]
    file_type = [ '_customizecards.dat',
                  '_extramodels.dat',
                  '_proc_card.dat',
                  '_run_card.dat' ]

    # cp directories
    for mass in mass_list:
        for decay in decay_percent:
            for type1 in folder_type:
                if mass == 1000 and decay == 10:
                    continue
                currFolder = f'TprimeBToTH_LH_M{mass}_decay{decay}{type1}'
                os.system(f'cp -r {refFolder}{type1} {currFolder}')

                # rename files as well
                for file1 in file_type:
                    os.system(f'mv {currFolder}/{refFolder}{type1}{file1} {currFolder}/{currFolder}{file1}')

                # sed on proc_card
                os.system(f'sed -i "s/M1000_decay10/M{mass}_decay{decay}/" {currFolder}/*proc_card.dat')

                # change mass and decay value in customize card
                os.system(f'sed -i "s/mass 6000006 1000/mass 6000006 {mass}/" {currFolder}/*customizecards.dat')
                os.system(f'sed -i "s/DECAY 6000006 10/DECAY 6000006 {decay}/" {currFolder}/*customizecards.dat')

                print(f'{currFolder} done')
                print('')


if __name__ == '__main__':
    main()
