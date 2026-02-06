
def get_valid_input(prompt, allowed_values=None, cast_type=str):
    while True:
        try:
            user_input = cast_type(input(prompt).strip())

            if allowed_values:
                # Convert both user input and allowed values to string for comparison
                allowed_str = [str(v).capitalize() for v in allowed_values]

                if str(user_input).capitalize() not in allowed_str:
                    allowed_display = f"({', '.join(allowed_str)})"
                    raise ValueError(f"Invalid choice! Allowed ranges: {allowed_display}")

            return str(user_input).capitalize()

        except ValueError as error_msg:
            print(f" Wrong Input:{error_msg}. Please Re-enter!\n")