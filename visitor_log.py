import os
import datetime

class DuplicateVisitorError(Exception):
    pass


class EarlyVisitorError(Exception):
    pass

def add_visitor():
    filename = "visitors.txt"
    visitor_name = input("Enter visitor name: ").strip()

    
    if not os.path.exists(filename):
        with open(filename, "w") as f:
            pass  

    try:
        with open(filename, "r") as f:
            lines = f.readlines()
            last_line = lines[-1].strip() if lines else None

        if last_line:
            last_name, last_time = last_line.split(" - ")
            
            if last_name == visitor_name:
                raise DuplicateVisitorError(f"Duplicate visitor: {visitor_name}")

            
            last_time = datetime.datetime.strptime(last_time, "%Y-%m-%d %H:%M:%S")
            now = datetime.datetime.now()
            diff = (now - last_time).total_seconds()

            if diff < 300:  
                raise EarlyVisitorError(
                    f"Too soon! Next visitor allowed after "
                    f"{(300 - int(diff))} seconds."
                )

        
        with open(filename, "a") as f:
            timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{visitor_name} - {timestamp}\n")

        print(f"Visitor {visitor_name} added successfully.")

    except DuplicateVisitorError as e:
        print("Error:", e)

    except EarlyVisitorError as e:
        print("Error:", e)

    except Exception as e:
        print("An unexpected error occurred:", e)

if __name__ == "__main__":
    add_visitor()
