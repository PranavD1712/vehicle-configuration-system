class Car:
    def __init__(self, colour, infotainment, ventilated_seats, tank_capacity, battery_capacity, engine, motor, torq, battery_range,
                 mileage, esc, airbags, parking_sensors, global_ncap_rating, boot_space, ignition, alloy_wheels, sunroof):

        self.colour = colour
        self.infotainment = infotainment
        self.ventilated_seats = ventilated_seats
        self.tank_capacity = tank_capacity
        self.battery_capacity = battery_capacity
        self.engine = engine
        self.motor = motor
        self.torq = torq
        self.battery_range = battery_range
        self.mileage = mileage
        self.esc = esc
        self.airbags = airbags
        self.parking_sensors = parking_sensors
        self.global_ncap_rating = global_ncap_rating
        self.boot_space = boot_space
        self.ignition = ignition
        self.alloy_wheels = alloy_wheels
        self.sunroof = sunroof


    def __str__(self):
        return (f"Torq: {self.torq}\n"
                f"Stability Control: {self.esc}\n"
                f"Airbags: {self.airbags}\n"
                f"Parking Sensors: {self.parking_sensors}\n"
                f"Global NCAP Rating: {self.global_ncap_rating}\n"
                f"Bootspace: {self.boot_space}\n"
                f"Ignition: {self.ignition}\n"
                f"Alloy Wheels: {self.alloy_wheels}\n"
                f"Sunroof: {self.sunroof}\n")



class M01(Car):  # M01: Manual Gasoline
    def __init__(self, colour, infotainment, ventilated_seats, engine="2130cc", tank_capacity="68 ltrs", battery_capacity="NA", torq="170nm",
                 mileage="23kmpl", esc="Yes", airbags="6", parking_sensors="Yes(360 View Support)", global_ncap_rating="*****", boot_space="330ltrs",
                 ignition="Manual(Key)", alloy_wheels="17.5", sunroof="Yes(Electronically Adjustable)"):

        super().__init__(colour=colour, infotainment=infotainment, ventilated_seats=ventilated_seats,tank_capacity=tank_capacity,
                         battery_capacity=battery_capacity, engine=engine, motor="NA", torq=torq, battery_range="NA", mileage=mileage,
                         esc=esc, airbags=airbags, parking_sensors=parking_sensors, global_ncap_rating=global_ncap_rating, boot_space=boot_space,
                         ignition=ignition, alloy_wheels=alloy_wheels, sunroof=sunroof)

    def __str__(self):
        return (f"\nPreference Saved Successfully!\n"
                f"\nM01 Manual Gasoline Car:\n"
                f"Colour: {self.colour}\n"
                f"Infotainment System: {self.infotainment}\n"
                f"Seat Ventilation: {self.ventilated_seats}\n"
                f"<<<< Other Specifications >>>>\n"
                f"Tank capacity: {self.tank_capacity}\n"
                f"Engine: {self.engine}\n"
                f"Mileage: {self.mileage}\n"
                f"{super().__str__()}")


class M02(Car):  # M02: Automatic Gasoline
    def __init__(self, colour, infotainment, ventilated_seats, engine="2080cc", tank_capacity="68 ltrs" ,battery_capacity="NA", torq="170nm",
                 mileage="23kmpl", esc="Yes", airbags="6", parking_sensors="Yes(360 View Support)", global_ncap_rating="*****", boot_space="330ltrs",
                 ignition="Push Button", alloy_wheels="17.5", sunroof="Yes(Electronically Adjustable)"):

        super().__init__(colour=colour, infotainment=infotainment, ventilated_seats=ventilated_seats, tank_capacity=tank_capacity,
                         battery_capacity=battery_capacity, engine=engine, motor="NA",torq=torq, battery_range="NA", mileage=mileage, esc=esc,
                         airbags=airbags, parking_sensors=parking_sensors, global_ncap_rating=global_ncap_rating,boot_space=boot_space,
                         ignition=ignition, alloy_wheels=alloy_wheels, sunroof=sunroof)

    def __str__(self):
        return (f"\nPreference Saved Successfully!\n"
                f"\nM02 Automatic Gasoline Car:\n"
                f"Colour: {self.colour}\n"
                f"Infotainment System: {self.infotainment}\n"
                f"Seat Ventilation: {self.ventilated_seats}\n"
                f"<<<< Other Specifications >>>>\n"
                f"Tank capacity: {self.tank_capacity}\n"
                f"Engine: {self.engine}\n"
                f"Mileage: {self.mileage}\n"
                f"{super().__str__()}")


class M03(Car):  # M03: Automatic Electric
    def __init__(self, colour, infotainment, ventilated_seats, battery_capacity="500 kWh", motor="176 HP", engine="2080cc", torq="230nm", battery_range="45.6kWh",
                 esc="Yes", airbags="6",parking_sensors="Yes(360 View Support)", global_ncap_rating="*****", boot_space="330ltrs",
                 ignition="Push Button", alloy_wheels="17.5", sunroof="Yes(Electronically Adjustable)"):

        super().__init__(colour=colour, infotainment=infotainment, ventilated_seats=ventilated_seats, battery_capacity=battery_capacity,
                         tank_capacity="NA", motor=motor, engine=engine,torq=torq, battery_range=battery_range, mileage="NA",
                         esc=esc, airbags=airbags, parking_sensors=parking_sensors, global_ncap_rating=global_ncap_rating,
                         boot_space=boot_space, ignition=ignition, alloy_wheels=alloy_wheels, sunroof=sunroof)

    def __str__(self):
        return (f"\nPreference Saved Successfully!\n"
                f"\nM03 Automatic Electric Car:\n"
                f"Colour: {self.colour}\n"
                f"Infotainment System: {self.infotainment}\n"
                f"Seat Ventilation: {self.ventilated_seats}\n"
                f"<<<< Other Specifications >>>>\n"
                f"Battery Capacity: {self.battery_capacity}\n"
                f"Motor: {self.motor}\n"
                f"Battery Range: {self.battery_range}\n"
                f"{super().__str__()}")


class M04(Car):  # M04: Hybrid (Gasoline + Electric)
    def __init__(self, colour, infotainment, ventilated_seats, tank_capacity="40 ltrs", battery_capacity="550 kWh", engine="2080cc", motor="Hybrid Motor",
                 torq="230nm", mileage="21 kmpl", battery_range="45.6kWh", esc="Yes", airbags="6", parking_sensors="Yes(360 View Support)",
                 global_ncap_rating="*****", boot_space="330ltrs",ignition="Push Button", alloy_wheels="17.5", sunroof="Yes(Electronically Adjustable)"):

        super().__init__(colour=colour, infotainment=infotainment, ventilated_seats=ventilated_seats,tank_capacity=tank_capacity, battery_capacity=battery_capacity,
                         engine=engine, motor=motor, torq=torq, battery_range=battery_range, mileage=mileage, esc=esc,airbags=airbags, parking_sensors=parking_sensors,
                         global_ncap_rating=global_ncap_rating, boot_space=boot_space, ignition=ignition,alloy_wheels=alloy_wheels, sunroof=sunroof)

    def __str__(self):
        return (f"\nPreference Saved Successfully!\n"
                f"\nM04 Hybrid Car:\n"
                f"Colour: {self.colour}\n"
                f"Infotainment System: {self.infotainment}\n"
                f"Seat Ventilation: {self.ventilated_seats}\n"
                f"<<<< Other Specifications >>>>\n"
                f"Tank capacity: {self.tank_capacity}\n"
                f"Battery Capacity: {self.battery_capacity}\n"
                f"Motor: Hybrid Motor\n"
                f"Mileage: {self.mileage}\n"
                f"{super().__str__()}")