import pywhatkit as kit

phone_number = input("Phone number (+91): ")
message = input("Enter message: ")

kit.sendwhatmsg_instantly(
        phone_no=phone_number,
        message=message,
        wait_time=15,
        tab_close=False,
        close_time=15
    )

print("Message sending process completed.")