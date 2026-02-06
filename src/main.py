import timeit
setup='''from model_classes import M01, M02, M03, M04
from validation import get_valid_input'''


def check_pass():
    #print(Welcome To MG Tech works!\n)
    #print(Let's explore more with SUVs designed for your comfort-'Wherever the road takes you'..!)

    while True:
        transmission = input("Which transmission do you prefer? (Manual / Automatic): ").strip().lower()

        if transmission == "manual":
            print("\nIn manual Transmission we have only One variant: Gasoline!")
            print("--- Detailing Manual Gasoline Car (M01) ---")

            m1 = M01(colour=get_valid_input("Colour (Available options[Red, White, Black, Grey]): ", allowed_values=["Red", "White", "Black", "Grey"]),
                     infotainment=get_valid_input("Infotainment system (Available options[Apple-carplay, Android-auto, Both, No]): ", allowed_values=["Apple-carplay", "Android-auto", "Both", "No"]),
                     ventilated_seats="No", engine="2130cc", tank_capacity="80 ltrs", torq="170nm", mileage="23kmpl", esc="Yes", airbags="6", parking_sensors="Yes(360 View Support)", global_ncap_rating="*****",
                     boot_space="330ltrs", ignition="Manual(Key)", alloy_wheels="17.5", sunroof="Yes(Electronically Adjustable)")
            print(m1)
            return

        elif transmission == "automatic":
            auto_type = input("Which automatic? (Gasoline / Electric / Hybrid): ").strip().lower()

            if auto_type == "gasoline":
                print("\n--- Detailing Automatic Gasoline Car (M02) ---")
                m2 = M02(colour=get_valid_input("Colour (Available options[Red, White, Black, Grey]): ", allowed_values=["Red", "White", "Black", "Grey"]),
                         infotainment=get_valid_input("Infotainment system (Available options[Apple-carplay, Android-auto, Both, No]): ", allowed_values=["Apple-carplay", "Android-auto", "Both", "No"]),
                         ventilated_seats=get_valid_input("Ventilated Seats: ", allowed_values=["Yes", "No"]),
                         engine="2080cc",  tank_capacity="68 ltrs", torq="170nm", mileage="23kmpl", esc="Yes", airbags="6",
                         parking_sensors="Yes(360 View Support)", global_ncap_rating="*****", boot_space="330ltrs", ignition="Push Button",
                         alloy_wheels="17.5", sunroof="Yes(Electronically Adjustable)")
                print(m2)
                return

            elif auto_type == "electric":
                print("\n--- Detailing Automatic Electric Car (M03) ---")
                m3 =M03(colour=get_valid_input("Colour (Available options[Red, White, Black, Grey]): ", allowed_values=["Red", "White", "Black", "Grey"]),
                         infotainment=get_valid_input("Infotainment system (Available options[Apple-carplay, Android-auto, Both, No]): ", allowed_values=["Apple-carplay", "Android-auto", "Both", "No"]),
                         ventilated_seats=get_valid_input("Ventilated Seats: ", allowed_values=["Yes", "No"]), battery_capacity="500 kWh", motor="176 HP",
                         engine="2080cc", torq="230nm", battery_range="45.6kWh", esc="Yes", airbags="6",
                         parking_sensors="Yes(360 View Support)", global_ncap_rating="*****", boot_space="330ltrs",
                         ignition="Push Button", alloy_wheels="17.5",
                         sunroof="Yes(Electronically Adjustable)")
                print(m3)
                return

            elif auto_type == "hybrid":
                print("\n--- Detailing Hybrid Car (M04) ---")
                m4 = M04(colour=get_valid_input("Colour (Available options[Red, White, Black, Grey]): ",allowed_values=["Red", "White", "Black", "Grey"]),
                         infotainment=get_valid_input("Infotainment system (Available options[Apple-carplay, Android-auto, Both, No]): ", allowed_values=["Apple-carplay", "Android-auto", "Both", "No"]),
                         ventilated_seats=get_valid_input("Ventilated Seats: ", allowed_values=["Yes", "No"]),
                         tank_capacity="40 ltrs", battery_capacity="350 kWh", engine="2080cc",  motor="Hybrid Motor", torq="230nm", battery_range="45.6 kWh", mileage="21 kmpl", esc="Yes", airbags="6", parking_sensors="Yes(360 View Support)",
                         global_ncap_rating="*****", boot_space="280 ltrs",
                         ignition="Push Button", alloy_wheels="17.8", sunroof="Yes(Electronically Adjustable)")
                print(m4)
                return

            else:
                print("Invalid automatic variant! Choose (Gasoline, Electric, or Hybrid).\n")

        else:
            print("Invalid transmission variant! Please choose (Manual or Automatic)\n")


code='''check_pass()'''


c=timeit.timeit(stmt=code,setup=setup,number=1)
print("time taken:", c)
