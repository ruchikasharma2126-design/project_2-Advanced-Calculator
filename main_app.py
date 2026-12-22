import tkinter as tk
from tkinter import ttk
from datetime import datetime
import calendar
import time
import threading
import winsound

# Main Window
root = tk.Tk()
root.title("20-in-1 Master Smart Calculator")
root.geometry("900x650")
root.configure(bg="#20242c")
root.resizable(True, True)


#Main Heading
title = tk.Label(
    root,
    text="20-in-1 MASTER SMART CALCULATOR",
    font=("Arial", 22, "bold"),
    bg="#20242c",
    fg="white"
)
title.pack(pady=20)

subtitle = tk.Label(
    root,
    text="Your All-in-One Calculation Suite",
    font=("Arial", 11),
    bg="#20242c",
    fg="#b0bec5"
)
subtitle.pack()

date_label = tk.Label(
    root,
    text=datetime.now().strftime("%d-%m-%y | %I:%M %p"),
    font=("Arial", 10),
    bg="#20242c",
    fg="white"
)
date_label.pack(pady=15)

# Features Buttons

def open_scientific():
    import subprocess
    import sys
    subprocess.Popen(["python", "calculator_gui.py"]) 

def open_electricity_calculator():
    win = tk.Toplevel(root)
    win.title("Electricity Bill Calculator")
    win.geometry("430x480")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="ELECTRICITY BILL CALCULATOR",
        font=("Arial", 18, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=25)

    tk.Label(
        win, text="Electricity Units Consumed (kWh)",
        bg="#20242c", fg="white"
    ).pack()

    units = tk.Entry(win, font=("Arial", 14))
    units.pack(pady=10)

    tk.Label(
        win, text="Rate per Unit (₹)",
        bg="#20242c", fg="white"
    ).pack()

    rate = tk.Entry(win, font=("Arial", 14))
    rate.pack(pady=10)

    tk.Label(
        win, text="Fixed Charges (₹)",
        bg="#20242c", fg="white"
    ).pack()

    fixed = tk.Entry(win, font=("Arial", 14))
    fixed.insert(0, "0")
    fixed.pack(pady=10)

    result = tk.Label(
        win, text="Bill details will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            u = float(units.get())
            r = float(rate.get())
            f = float(fixed.get())

            if u < 0 or r < 0 or f < 0:
                raise ValueError

            energy_charge = u * r
            total = energy_charge + f

            result.config(
                text=f"Units Consumed: {u:g} kWh\n"
                     f"Energy Charges: ₹{energy_charge:.2f}\n"
                     f"Fixed Charges: ₹{f:.2f}\n"
                     f"Total Bill: ₹{total:.2f}"
            )

        except ValueError:
            result.config(text="Please enter valid values!")

    tk.Button(
        win, text="Calculate Bill",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)


def open_fuel_calculator():
    win = tk.Toplevel(root)
    win.title("Fuel Cost & Mileage Calculator")
    win.geometry("430x480")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="FUEL COST CALCULATOR",
        font=("Arial", 19, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    def add_field(label):
        tk.Label(
            win, text=label,
            bg="#20242c", fg="white"
        ).pack()

        entry = tk.Entry(win, font=("Arial", 13))
        entry.pack(pady=8)
        return entry

    distance = add_field("Travel Distance (KM)")
    mileage = add_field("Vehicle Mileage (KM/L)")
    fuel_price = add_field("Fuel Price (₹/L)")

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            km = float(distance.get())
            avg = float(mileage.get())
            price = float(fuel_price.get())

            if km <= 0 or avg <= 0 or price < 0:
                raise ValueError

            fuel_needed = km / avg
            total_cost = fuel_needed * price

            result.config(
                text=f"Distance: {km:.2f} KM\n"
                     f"Fuel Required: {fuel_needed:.2f} L\n"
                     f"Total Fuel Cost: ₹{total_cost:.2f}"
            )

        except ValueError:
            result.config(text="Please enter valid values!")

    tk.Button(
        win, text="Calculate Fuel Cost",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)


def open_date_difference():
    win = tk.Toplevel(root)
    win.title("Date Difference Calculator")
    win.geometry("420x430")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="DATE DIFFERENCE CALCULATOR",
        font=("Arial", 17, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=25)

    tk.Label(win, text="Start Date (DD-MM-YYYY)",
             bg="#20242c", fg="white").pack()

    start = tk.Entry(win, font=("Arial", 14))
    start.pack(pady=10)

    tk.Label(win, text="End Date (DD-MM-YYYY)",
             bg="#20242c", fg="white").pack()

    end = tk.Entry(win, font=("Arial", 14))
    end.pack(pady=10)

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            d1 = datetime.strptime(start.get(), "%d-%m-%Y").date()
            d2 = datetime.strptime(end.get(), "%d-%m-%Y").date()

            if d2 < d1:
                d1, d2 = d2, d1

            years = d2.year - d1.year
            months = d2.month - d1.month
            days = d2.day - d1.day

            if days < 0:
                months -= 1
                previous_month = d2.month - 1 or 12
                previous_year = d2.year if d2.month > 1 else d2.year - 1
                days += calendar.monthrange(
                    previous_year, previous_month
                )[1]

            if months < 0:
                years -= 1
                months += 12

            total_days = (d2 - d1).days

            result.config(
                text=f"Difference: {years} Years, "
                     f"{months} Months, {days} Days\n"
                     f"Total Days: {total_days}"
            )

        except ValueError:
            result.config(text="Enter dates in DD-MM-YYYY format!")

    tk.Button(
        win, text="Calculate Difference",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)


def open_fd_rd_calculator():
    win = tk.Toplevel(root)
    win.title("FD / RD Calculator")
    win.geometry("450x550")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="FD / RD CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    deposit_type = tk.StringVar(value="FD")

    tk.Label(
        win, text="Select Deposit Type",
        bg="#20242c", fg="white"
    ).pack()

    ttk.Combobox(
        win, textvariable=deposit_type,
        values=["FD", "RD"], state="readonly"
    ).pack(pady=8)

    def add_field(label):
        tk.Label(
            win, text=label,
            bg="#20242c", fg="white"
        ).pack()

        entry = tk.Entry(win, font=("Arial", 13))
        entry.pack(pady=7)
        return entry

    amount = add_field("Deposit Amount (₹)")
    rate = add_field("Annual Interest Rate (%)")
    years = add_field("Duration (Years)")

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            p = float(amount.get())
            r = float(rate.get()) / 100
            t = float(years.get())

            if p <= 0 or r < 0 or t <= 0:
                raise ValueError

            if deposit_type.get() == "FD":
                total = p * (1 + r / 4) ** (4 * t)
                invested = p
            else:
                monthly_rate = r / 12
                n = int(t * 12)
                invested = p * n

                if monthly_rate == 0:
                    total = invested
                else:
                    total = p * (
                        ((1 + monthly_rate) ** n - 1)
                        / monthly_rate
                    ) * (1 + monthly_rate)

            interest = total - invested

            result.config(
                text=f"Invested Amount: ₹{invested:,.2f}\n"
                     f"Interest Earned: ₹{interest:,.2f}\n"
                     f"Maturity Amount: ₹{total:,.2f}"
            )

        except ValueError:
            result.config(text="Please enter valid values!")

    tk.Button(
        win, text="Calculate",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)


def open_stopwatch_timer():
    win = tk.Toplevel(root)
    win.title("Stopwatch & Timer")
    win.geometry("450x500")
    win.configure(bg="#20242c")

    seconds = 0
    running = False
    timer_id = None

    tk.Label(
        win, text="STOPWATCH & TIMER",
        font=("Arial", 19, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    display = tk.Label(
        win, text="00:00:00",
        font=("Arial", 32, "bold"),
        bg="#20242c", fg="#79b8ff"
    )
    display.pack(pady=20)

    def format_time(value):
        hours = value // 3600
        minutes = (value % 3600) // 60
        secs = value % 60
        return f"{hours:02d}:{minutes:02d}:{secs:02d}"

    def stopwatch_tick():
        nonlocal seconds, timer_id

        if running:
            seconds += 1
            display.config(text=format_time(seconds))
            timer_id = win.after(1000, stopwatch_tick)

    def start():
        nonlocal running
        if not running:
            running = True
            stopwatch_tick()

    def pause():
        nonlocal running, timer_id
        running = False
        if timer_id is not None:
            win.after_cancel(timer_id)
            timer_id = None

    def reset():
        nonlocal seconds, running, timer_id
        pause()
        seconds = 0
        display.config(text="00:00:00")

    tk.Label(
        win, text="STOPWATCH",
        bg="#20242c", fg="white",
        font=("Arial", 13, "bold")
    ).pack()

    tk.Button(win, text="Start", command=start,
              bg="#27ae60", fg="white").pack(pady=5)

    tk.Button(win, text="Pause", command=pause,
              bg="#e67e22", fg="white").pack(pady=5)

    tk.Button(win, text="Reset", command=reset,
              bg="#c0392b", fg="white").pack(pady=5)

    tk.Label(
        win, text="TIMER (Minutes)",
        bg="#20242c", fg="white",
        font=("Arial", 13, "bold")
    ).pack(pady=12)

    timer_entry = tk.Entry(win, font=("Arial", 13))
    timer_entry.pack()

    countdown_running = False
    countdown_id = None
    remaining = 0

    def countdown_tick():
        nonlocal remaining, countdown_id, countdown_running

        if not countdown_running:
            return

        display.config(text=format_time(remaining))

        if remaining <= 0:
            countdown_running = False
            countdown_id = None
            display.config(text="TIME UP!")
            return

        remaining -= 1
        countdown_id = win.after(1000, countdown_tick)

    def start_timer():
        nonlocal remaining, countdown_running

        try:
            if countdown_running:
                return

            minutes = float(timer_entry.get())

            if minutes <= 0:
                raise ValueError

            remaining = int(minutes * 60)
            countdown_running = True
            countdown_tick()

        except ValueError:
            display.config(text="Invalid time")

    def stop_timer():
        nonlocal countdown_running, countdown_id
        countdown_running = False

        if countdown_id is not None:
            win.after_cancel(countdown_id)
            countdown_id = None

    tk.Button(
        win, text="Start Timer",
        command=start_timer,
        bg="#3498db", fg="white"
    ).pack(pady=8)

    tk.Button(
        win, text="Stop Timer",
        command=stop_timer,
        bg="#c0392b", fg="white"
    ).pack(pady=5)


def open_discount_calculator():
    win = tk.Toplevel(root)
    win.title("Discount Calculator")
    win.geometry("420x430")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="DISCOUNT CALCULATOR",
        font=("Arial", 18, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=25)

    tk.Label(win, text="Original Price (₹)",
             bg="#20242c", fg="white").pack()

    price = tk.Entry(win, font=("Arial", 14))
    price.pack(pady=10)

    tk.Label(win, text="Discount (%)",
             bg="#20242c", fg="white").pack()

    discount = tk.Entry(win, font=("Arial", 14))
    discount.pack(pady=10)

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            p = float(price.get())
            d = float(discount.get())

            if p < 0 or d < 0 or d > 100:
                raise ValueError

            saved = p * d / 100
            final = p - saved

            result.config(
                text=f"Original Price: ₹{p:.2f}\n"
                     f"Discount: ₹{saved:.2f}\n"
                     f"Final Price: ₹{final:.2f}"
            )

        except ValueError:
            result.config(text="Enter valid values!")

    tk.Button(
        win, text="Calculate Discount",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_sip_calculator():
    win = tk.Toplevel(root)
    win.title("SIP Calculator")
    win.geometry("450x500")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="SIP CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    def add_field(label):
        tk.Label(
            win, text=label,
            bg="#20242c", fg="white"
        ).pack()

        entry = tk.Entry(win, font=("Arial", 13))
        entry.pack(pady=8)
        return entry

    monthly = add_field("Monthly Investment (₹)")
    rate = add_field("Expected Annual Return (%)")
    years = add_field("Investment Period (Years)")

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            p = float(monthly.get())
            r = float(rate.get()) / 1200
            n = int(float(years.get()) * 12)

            if p <= 0 or n <= 0 or r < 0:
                raise ValueError

            if r == 0:
                total = p * n
            else:
                total = p * (((1 + r) ** n - 1) / r) * (1 + r)

            invested = p * n
            profit = total - invested

            result.config(
                text=f"Invested Amount: ₹{invested:,.2f}\n"
                     f"Estimated Returns: ₹{profit:,.2f}\n"
                     f"Total Value: ₹{total:,.2f}"
            )

        except ValueError:
            result.config(text="Please enter valid values!")

    tk.Button(
        win, text="Calculate SIP",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_gst_calculator():
    win = tk.Toplevel(root)
    win.title("GST Calculator")
    win.geometry("450x450")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="GST CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(
        win, text="Enter Amount (₹)",
        bg="#20242c", fg="white"
    ).pack()

    amount = tk.Entry(win, font=("Arial", 14))
    amount.pack(pady=10)

    tk.Label(
        win, text="Select GST Rate",
        bg="#20242c", fg="white"
    ).pack()

    gst_rate = tk.StringVar(value="18")

    ttk.Combobox(
        win, textvariable=gst_rate,
        values=["5", "12", "18", "28"],
        state="readonly"
    ).pack(pady=10)

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            price = float(amount.get())
            rate = float(gst_rate.get())

            gst = price * rate / 100
            total = price + gst

            result.config(
                text=f"Base Amount: ₹{price:.2f}\n"
                     f"GST Amount: ₹{gst:.2f}\n"
                     f"Final Amount: ₹{total:.2f}"
            )

        except ValueError:
            result.config(text="Enter a valid amount!")

    tk.Button(
        win, text="Calculate GST",
        command=calculate,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_alarm():
    win = tk.Toplevel(root)
    win.title("Alarm Clock")
    win.geometry("400x400")
    win.configure(bg="#20242c")

    alarm_running = False

    tk.Label(
        win,
        text="ALARM CLOCK",
        font=("Arial", 20, "bold"),
        bg="#20242c",
        fg="white"
    ).pack(pady=25)

    tk.Label(
        win,
        text="Set Alarm Time (HH:MM:SS)",
        bg="#20242c",
        fg="white"
    ).pack()

    alarm_time = tk.Entry(win, font=("Arial", 16), justify="center")
    alarm_time.pack(pady=15)
    alarm_time.insert(0, "07:00:00")

    status = tk.Label(
        win, text="Alarm not set",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    status.pack(pady=15)

    def check_alarm(target):
        nonlocal alarm_running

        while alarm_running:
            if datetime.now().strftime("%H:%M:%S") == target:
                alarm_running = False
                win.after(0, ring_alarm)
                return
            time.sleep(0.5)

    def ring_alarm():
        status.config(text="ALARM RINGING!", fg="#ff5555")
        winsound.MessageBeep(winsound.MB_ICONEXCLAMATION)
        stop_button.config(state="normal")

    def start_alarm():
        nonlocal alarm_running

        try:
            target = alarm_time.get().strip()
            datetime.strptime(target, "%H:%M:%S")

            alarm_running = True
            status.config(text=f"Alarm set for {target}", fg="#2ecc71")
            stop_button.config(state="disabled")

            threading.Thread(
                target=check_alarm,
                args=(target,),
                daemon=True
            ).start()

        except ValueError:
            status.config(text="Use HH:MM:SS format", fg="red")

    def stop_alarm():
        nonlocal alarm_running
        alarm_running = False
        winsound.PlaySound(None, winsound.SND_PURGE)
        status.config(text="Alarm stopped", fg="#79b8ff")
        stop_button.config(state="disabled")

    tk.Button(
        win, text="Set Alarm",
        command=start_alarm,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

    stop_button = tk.Button(
        win, text="Stop Alarm",
        command=stop_alarm,
        bg="#e74c3c", fg="white",
        font=("Arial", 12, "bold"),
        state="disabled"
    )
    stop_button.pack(pady=10)


def open_temperature_calculator():
    win = tk.Toplevel(root)
    win.title("Temperature Calculator")
    win.geometry("400x450")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="Temperature Calculator",
        font=("Arial", 18, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="Enter Temperature:",
             bg="#20242c", fg="white").pack()

    temp = tk.Entry(win, font=("Arial", 12))
    temp.pack(pady=10)

    tk.Label(win, text="From:",
             bg="#20242c", fg="white").pack()

    from_unit = tk.StringVar(value="Celsius")

    tk.OptionMenu(
        win, from_unit, "Celsius", "Fahrenheit", "Kelvin"
    ).pack(pady=5)

    tk.Label(win, text="To:",
             bg="#20242c", fg="white").pack()

    to_unit = tk.StringVar(value="Fahrenheit")

    tk.OptionMenu(
        win, to_unit, "Celsius", "Fahrenheit", "Kelvin"
    ).pack(pady=5)

    def convert():
        try:
            value = float(temp.get())

            if from_unit.get() == "Celsius":
                celsius = value
            elif from_unit.get() == "Fahrenheit":
                celsius = (value - 32) * 5 / 9
            else:
                celsius = value - 273.15

            if to_unit.get() == "Celsius":
                result = celsius
            elif to_unit.get() == "Fahrenheit":
                result = (celsius * 9 / 5) + 32
            else:
                result = celsius + 273.15

            output.config(text=f"Result: {result:.2f}")

        except ValueError:
            output.config(text="Enter a valid number!")

    tk.Button(
        win, text="Convert",
        command=convert,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=20)

    output = tk.Label(
        win, text="",
        bg="#20242c", fg="#2ecc71",
        font=("Arial", 14, "bold")
    )
    output.pack(pady=10)

def open_currency_calculator():
    win = tk.Toplevel(root)
    win.title("Currency Calculator")
    win.geometry("400x400")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="Currency Calculator",
        font=("Arial", 18, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="Amount:", bg="#20242c", fg="white").pack()
    amount = tk.Entry(win, font=("Arial", 12))
    amount.pack(pady=8)

    tk.Label(
        win, text="Exchange Rate (1 unit = ? units):",
        bg="#20242c", fg="white"
    ).pack()

    rate = tk.Entry(win, font=("Arial", 12))
    rate.pack(pady=8)

    def convert():
        try:
            result = float(amount.get()) * float(rate.get())
            output.config(text=f"Converted Amount: {result:.2f}")
        except ValueError:
            output.config(text="Please enter valid numbers!")

    tk.Button(
        win, text="Convert",
        command=convert,
        bg="#3498db", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=20)

    output = tk.Label(
        win, text="",
        bg="#20242c", fg="#2ecc71",
        font=("Arial", 13, "bold")
    )
    output.pack(pady=10)

def open_age_calculator():
    win = tk.Toplevel(root)
    win.title("Age & Date Calculator")
    win.geometry("500x500")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="AGE & DATE CALCULATOR",
        font=("Arial", 19, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="Date of Birth (DD-MM-YYYY)",
             bg="#20242c", fg="white").pack()

    dob = tk.Entry(win, font=("Arial", 14))
    dob.pack(pady=10)

    result = tk.Label(
        win, text="Your age will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold")
    )
    result.pack(pady=25)

    def calculate():
        try:
            birth = datetime.strptime(
                dob.get(), "%d-%m-%Y"
            ).date()

            today = datetime.now().date()

            if birth > today:
                raise ValueError("Date cannot be in future")

            years = today.year - birth.year
            months = today.month - birth.month
            days = today.day - birth.day

            if days < 0:
                months -= 1
                previous_month = today.month - 1 or 12
                previous_year = today.year if today.month > 1 else today.year - 1
                days += calendar.monthrange(
                    previous_year, previous_month
                )[1]

            if months < 0:
                years -= 1
                months += 12

            next_birthday = birth.replace(year=today.year)

            if next_birthday <= today:
                next_birthday = birth.replace(year=today.year + 1)

            remaining = (next_birthday - today).days
            total_days = (today - birth).days

            result.config(
                text=f"Age: {years} Years, {months} Months, {days} Days\n"
                     f"Total Days Lived: {total_days}\n"
                     f"Next Birthday: {remaining} Days Left"
            )

        except Exception as e:
            result.config(text="Error: " + str(e))

    tk.Button(
        win, text="Calculate Age",
        command=calculate,
        bg="#394454", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_health_calculator():
    win = tk.Toplevel(root)
    win.title("Health Calculator")
    win.geometry("500x500")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="HEALTH / BMI CALCULATOR",
        font=("Arial", 19, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="Height (cm)",
             bg="#20242c", fg="white").pack()

    height = tk.Entry(win, font=("Arial", 14))
    height.pack(pady=10)

    tk.Label(win, text="Weight (kg)",
             bg="#20242c", fg="white").pack()

    weight = tk.Entry(win, font=("Arial", 14))
    weight.pack(pady=10)

    result = tk.Label(
        win, text="BMI result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 13, "bold")
    )
    result.pack(pady=25)

    def calculate():
        try:
            h = float(height.get()) / 100
            w = float(weight.get())

            if h <= 0 or w <= 0:
                raise ValueError("Enter positive values")

            bmi = w / (h * h)

            if bmi < 18.5:
                category = "Underweight"
            elif bmi < 25:
                category = "Normal Weight"
            elif bmi < 30:
                category = "Overweight"
            else:
                category = "Obese"

            result.config(
                text=f"Your BMI: {bmi:.2f}\n"
                     f"Category: {category}"
            )

        except Exception as e:
            result.config(text="Error: " + str(e))

    tk.Button(
        win, text="Calculate BMI",
        command=calculate,
        bg="#394454", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_gold_calculator():
    win = tk.Toplevel(root)
    win.title("Gold Calculator")
    win.geometry("500x550")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="GOLD PRICE CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="24K Gold Price per Gram (₹)",
             bg="#20242c", fg="white").pack()

    price = tk.Entry(win, font=("Arial", 14))
    price.pack(pady=8)

    tk.Label(win, text="Gold Weight (Grams)",
             bg="#20242c", fg="white").pack()

    weight = tk.Entry(win, font=("Arial", 14))
    weight.pack(pady=8)

    tk.Label(win, text="Gold Purity",
             bg="#20242c", fg="white").pack()

    purity = ttk.Combobox(
        win, values=["24K", "22K", "18K"],
        state="readonly", font=("Arial", 12)
    )
    purity.set("22K")
    purity.pack(pady=8)

    tk.Label(win, text="Making Charges (%)",
             bg="#20242c", fg="white").pack()

    making = tk.Entry(win, font=("Arial", 14))
    making.insert(0, "10")
    making.pack(pady=8)

    result = tk.Label(
        win, text="Final price will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 13, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            rate = float(price.get())
            grams = float(weight.get())
            making_rate = float(making.get())

            purity_value = {
                "24K": 24,
                "22K": 22,
                "18K": 18
            }

            gold_rate = rate * purity_value[purity.get()] / 24
            gold_cost = gold_rate * grams
            making_cost = gold_cost * making_rate / 100
            gst = (gold_cost + making_cost) * 0.03
            total = gold_cost + making_cost + gst

            result.config(
                text=f"Gold Value: ₹{gold_cost:,.2f}\n"
                     f"Making Charges: ₹{making_cost:,.2f}\n"
                     f"GST (3%): ₹{gst:,.2f}\n"
                     f"Final Price: ₹{total:,.2f}"
            )

        except Exception as e:
            result.config(text="Error: " + str(e))

    tk.Button(
        win, text="Calculate Gold Price",
        command=calculate,
        bg="#394454", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_unit_converter():
    win = tk.Toplevel(root)
    win.title("Unit Converter")
    win.geometry("500x500")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="UNIT CONVERTER",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    categories = {
        "Length": {
            "Meter": 1,
            "Kilometer": 1000,
            "Centimeter": 0.01,
            "Millimeter": 0.001,
            "Mile": 1609.34,
            "Foot": 0.3048
        },
        "Weight": {
            "Kilogram": 1,
            "Gram": 0.001,
            "Pound": 0.453592,
            "Milligram": 0.000001
        }
    }

    category = tk.StringVar(value="Length")
    source = tk.StringVar()
    target = tk.StringVar()

    value = tk.Entry(win, font=("Arial", 14))
    value.pack(pady=12)

    cat_box = ttk.Combobox(
        win, textvariable=category,
        values=list(categories), state="readonly"
    )
    cat_box.pack(pady=8)

    from_box = ttk.Combobox(win, textvariable=source, state="readonly")
    from_box.pack(pady=8)

    to_box = ttk.Combobox(win, textvariable=target, state="readonly")
    to_box.pack(pady=8)

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 13, "bold")
    )
    result.pack(pady=15)

    def update_units(event=None):
        units = list(categories[category.get()])
        from_box["values"] = units
        to_box["values"] = units
        source.set(units[0])
        target.set(units[1])

    def convert():
        try:
            number = float(value.get())
            base = number * categories[category.get()][source.get()]
            answer = base / categories[category.get()][target.get()]
            result.config(text=f"Result: {answer:g} {target.get()}")
        except Exception as e:
            result.config(text="Error: " + str(e))

    cat_box.bind("<<ComboboxSelected>>", update_units)
    update_units()

    tk.Button(
        win, text="Convert",
        command=convert,
        bg="#394454", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)
 
def open_programmer():
    win = tk.Toplevel(root)
    win.title("Programmer Calculator")
    win.geometry("500x500")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="PROGRAMMER CALCULATOR",
        font=("Arial", 19, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="Enter Decimal Number",
             bg="#20242c", fg="white").pack()

    entry = tk.Entry(win, font=("Arial", 14))
    entry.pack(pady=8)

    result = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 12, "bold"), justify="left"
    )
    result.pack(pady=20)

    def convert():
        try:
            n = int(entry.get())

            result.config(
                text=f"Binary: {bin(n)}\n"
                     f"Octal: {oct(n)}\n"
                     f"Hexadecimal: {hex(n).upper()}\n"
                     f"Decimal: {n}"
            )
        except Exception as e:
            result.config(text="Error: " + str(e))

    tk.Button(
        win, text="Convert Number",
        command=convert,
        bg="#394454", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)   
 
def open_emi():
    win = tk.Toplevel(root)
    win.title("Loan EMI Calculator")
    win.geometry("500x500")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="LOAN EMI CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=20)

    tk.Label(win, text="Loan Amount (₹)",
             bg="#20242c", fg="white").pack()
    loan = tk.Entry(win, font=("Arial", 14))
    loan.pack(pady=8)

    tk.Label(win, text="Annual Interest Rate (%)",
             bg="#20242c", fg="white").pack()
    rate = tk.Entry(win, font=("Arial", 14))
    rate.pack(pady=8)

    tk.Label(win, text="Loan Tenure (Years)",
             bg="#20242c", fg="white").pack()
    years = tk.Entry(win, font=("Arial", 14))
    years.pack(pady=8)

    result = tk.Label(
        win, text="EMI will appear here",
        bg="#20242c", fg="#79b8ff",
        font=("Arial", 13, "bold")
    )
    result.pack(pady=20)

    def calculate():
        try:
            p = float(loan.get())
            r = float(rate.get()) / 1200
            n = int(float(years.get()) * 12)

            if p <= 0 or n <= 0 or r < 0:
                raise ValueError("Enter valid positive values.")

            if r == 0:
                emi = p / n
            else:
                emi = p * r * (1+r)**n / ((1+r)**n - 1)

            total = emi * n
            interest = total - p

            result.config(
                text=f"Monthly EMI: ₹{emi:,.2f}\n"
                     f"Total Payment: ₹{total:,.2f}\n"
                     f"Total Interest: ₹{interest:,.2f}"
            )

        except Exception as e:
            result.config(text="Error: " + str(e))

    tk.Button(
        win, text="Calculate EMI",
        command=calculate,
        bg="#394454", fg="white",
        font=("Arial", 12, "bold")
    ).pack(pady=10)

def open_matrix():
    import tkinter as tk
    import numpy as np

    win = tk.Toplevel(root)
    win.title("Matrix Calculator")
    win.geometry("500x550")
    win.configure(bg="#20242c")

    tk.Label(
        win, text="MATRIX CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c", fg="white"
    ).pack(pady=15)

    tk.Label(win, text="Enter Matrix A (example: 1,2;3,4)",
             bg="#20242c", fg="white").pack()

    entry_a = tk.Entry(win, font=("Arial", 14), width=30)
    entry_a.pack(pady=8)

    tk.Label(win, text="Enter Matrix B (example: 5,6;7,8)",
             bg="#20242c", fg="white").pack()

    entry_b = tk.Entry(win, font=("Arial", 14), width=30)
    entry_b.pack(pady=8)

    result_label = tk.Label(
        win, text="Result will appear here",
        bg="#20242c", fg="white",
        font=("Arial", 13)
    )
    result_label.pack(pady=20)

    def calculate(operation):
        try:
            a = np.array([
                list(map(float, row.split(",")))
                for row in entry_a.get().split(";")
            ])

            if operation == "Transpose":
                result = a.T
            elif operation == "Determinant":
                result = np.linalg.det(a)
            else:
                b = np.array([
                    list(map(float, row.split(",")))
                    for row in entry_b.get().split(";")
                ])

                if operation == "Addition":
                    result = a + b
                elif operation == "Subtraction":
                    result = a - b
                elif operation == "Multiplication":
                    result = a @ b

            result_label.config(text=str(result))

        except Exception as e:
            result_label.config(text="Error: " + str(e))

    for operation in [
        "Addition", "Subtraction", "Multiplication",
        "Transpose", "Determinant"
    ]:
        tk.Button(
            win, text=operation,
            font=("Arial", 12, "bold"),
            command=lambda op=operation: calculate(op),
            width=22
        ).pack(pady=5)
def open_graphing():
    import tkinter as tk 

    from tkinter import messagebox
    import numpy as np
    from matplotlib.figure import Figure 
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    graph_window = tk.Toplevel(root)
    graph_window.title("Graphing Calculator")
    graph_window.geometry("800x600")
    graph_window.configure(bg="#20242c")

    tk.Label(
        graph_window,
        text="GRAPHING CALCULATOR",
        font=("Arial", 20, "bold"),
        bg="#20242c",
        fg="white"
    ).pack(pady=15)

    equation_entry = tk.Entry(graph_window, font=("Arial", 14), width=30)
    equation_entry.pack(pady=10)
    equation_entry.insert(0, "x**2") 

    from matplotlib.figure import Figure
    from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

    figure = Figure(figsize=(7, 4), dpi=100)
    axis = figure.add_subplot(111)

    canvas = FigureCanvasTkAgg(figure, master=graph_window)
    canvas.get_tk_widget().pack(fill="both", expand=True)

    def plot_graph():
        x = np.linspace(-10, 10, 400)

        try:
            equation = equation_entry.get().replace("^", "**")
            y = eval(equation, {"__builtins__": {}}, {"x": x, "sin": np.sin, "cos": np.cos})

            axis.clear()
            axis.plot(x, y)
            axis.grid(True)
            axis.set_title(equation)
            canvas.draw()

        except Exception:
            messagebox.showerror("Error", "Invalid equation")  

    tk.Button(
        graph_window,
        text="Plot Graph",
        command=plot_graph
    ).pack(pady=10)          


features = [
    "Scientific Calculator",
    "Graphing Calculator",
    "Matrix Calculator",
    "Loan EMI Calculator",
    "Programmer Calculator",
    "Unit Converter",
    "Gold & Stocks",
    "Health Calculator",
    "Age & Date Calculator",
    "Currency Calculator",
    "Temperature Calculator",
    "Alarms",
    "GST Calculator",
    "SIP Calculator",
    "Discount Calculator",
    "Stopwatch & Timer",
    "FD/RD Calculator",
    "Date Difference Calculator",
    "Fuel Cost Calculator",
    "Electricity Bill Calculator",
]
# Scrollable Dashboard
main_canvas = tk.Canvas(
    root,
    bg="#20242c",
    highlightthickness=0
)

scrollbar = tk.Scrollbar(
    root,
    orient="vertical",
    command=main_canvas.yview
)

main_canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

main_canvas.configure(yscrollcommand=scrollbar.set)

button_frame = tk.Frame(main_canvas, bg="#20242c")

canvas_window = main_canvas.create_window(
    (0, 0),
    window=button_frame,
    anchor="nw"
)

def update_scroll(event):
    main_canvas.configure(
        scrollregion=main_canvas.bbox("all")
    )

def update_width(event):
    main_canvas.itemconfig(canvas_window, width=event.width)

button_frame.bind("<Configure>", update_scroll)
main_canvas.bind("<Configure>", update_width)

def mouse_scroll(event):
    main_canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")

root.bind_all("<MouseWheel>", mouse_scroll)

for i, feature in enumerate(features):
    btn = tk.Button(
        button_frame,
        text=feature,
        font=("Arial", 12, "bold"),
        bg="#394454",
        fg="white",
        width=22,
        height=3,
        activebackground="#52647d",
        command=(
            open_scientific if feature == "Scientific Calculator"
            else open_graphing if feature == "Graphing Calculator"
            else open_matrix if feature == "Matrix Calculator"
            else open_emi if feature == "Loan EMI Calculator" 
            else open_programmer if feature == "Programmer Calculator" 
            else open_unit_converter if feature == "Unit Converter" 
            else open_gold_calculator if feature == "Gold & Stocks"
            else open_health_calculator if feature == "Health Calculator"  
            else open_age_calculator if feature == "Age & Date Calculator" 
            else open_currency_calculator if feature == "Currency Calculator" 
            else open_temperature_calculator if feature == "Temperature Calculator"
            else open_alarm if feature == "Alarms"
            else open_gst_calculator if feature == "GST Calculator"
            else open_sip_calculator if feature == "SIP Calculator"
            else open_discount_calculator if feature == "Discount Calculator"
            else open_stopwatch_timer if feature == "Stopwatch & Timer"
            else open_fd_rd_calculator if feature == "FD/RD Calculator"
            else open_date_difference if feature == "Date Difference Calculator"
            else open_fuel_calculator if feature == "Fuel Cost Calculator"
            else open_electricity_calculator if feature == "Electricity Bill Calculator"
            else None
    )
    )

    btn.grid(
        row=i // 2,
        column=i % 2,
        padx=12,
        pady=10
    )
root.mainloop()