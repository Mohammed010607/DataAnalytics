from collections import deque

ticket_queue = deque()

def add_ticket():
    ticket = input("Enter ticket description: ")
    ticket_queue.append(ticket)
    print(f"Ticket added: {ticket}")

def serve_ticket():
    if ticket_queue:
        served = ticket_queue.popleft()
        print (f"Served ticket: {served}")

    else:
        print("No ticket served")

def display_tickets():
    if ticket_queue:
        print("\nPending Tickets: ")
        for i, ticket in enumerate(ticket_queue, start = 1):
            print(f"{i}.{ticket}")
    else:
        print("No pending tickets")

def main():
    while True:
        print ("\n- - - Customer Service Ticketing System ---")
        print ("1. Add Ticket ")
        print ("2. Serve Ticket ")
        print ("3. Display Tickets ")
        print ("4. Exit ")
        choice = input (" Enter your choice (1 -4): ")

        if choice == "1":
            add_ticket()
        elif choice == "2":
            serve_ticket()
        elif choice == "3":
            display_tickets()
        elif choice == "4":
            print("Existing systme")
            break
        else:
            print("Invalid choice")
if __name__ == "__main__":
    main()
