import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector
from datetime import datetime
import random
import re

# Database Connection
try:
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="DEEPAK",
        database="water_supply"
    )
    cursor = conn.cursor()
    print("Database connected successfully!")
    
    # Create or update tables with email column
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS bill_requests (
            request_id INT AUTO_INCREMENT PRIMARY KEY,
            consumer_id INT NOT NULL,
            units_consumed DECIMAL(10,2) NOT NULL,
            amount DECIMAL(10,2) NOT NULL,
            request_date TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
            status ENUM('Pending', 'Billed') DEFAULT 'Pending',
            FOREIGN KEY (consumer_id) REFERENCES consumers(consumer_id) ON DELETE CASCADE
        )
    """)
    
    # Add email column to consumers table if not exists
    cursor.execute("SHOW COLUMNS FROM consumers LIKE 'email'")
    if not cursor.fetchone():
        cursor.execute("ALTER TABLE consumers ADD COLUMN email VARCHAR(100)")
        print("Added email column to consumers table")
    
    # Add email column to users_login table if not exists
    cursor.execute("SHOW COLUMNS FROM users_login LIKE 'email'")
    if not cursor.fetchone():
        cursor.execute("ALTER TABLE users_login ADD COLUMN email VARCHAR(100)")
        print("Added email column to users_login table")
    
    conn.commit()
    
except Exception as e:
    print("Database Error:", e)
    messagebox.showerror("Database Error", f"Failed to connect: {e}")
    exit()

def center_window(window, width, height):
    screen_width = window.winfo_screenwidth()
    screen_height = window.winfo_screenheight()
    x = (screen_width - width) // 2
    y = (screen_height - height) // 2
    window.geometry(f'{width}x{height}+{x}+{y}')

def logout(current_window):
    if messagebox.askyesno("Logout", "Are you sure you want to logout?"):
        current_window.destroy()
        show_login()

def show_login():
    global root, entry_user, entry_pass
    root = tk.Tk()
    root.title("Water Supply System - Login")
    root.geometry("950x550")
    root.configure(bg="#F0F4F8")
    center_window(root, 950, 550)

    # Left Panel - Login Form
    left_panel = tk.Frame(root, bg="#FFFFFF", relief=tk.RAISED, bd=1)
    left_panel.place(relx=0, rely=0, relwidth=0.5, relheight=1)

    tk.Label(left_panel, text="💧 Water Supply System", 
             font=("Arial", 18, "bold"), bg="#FFFFFF", fg="#2C3E50").pack(pady=(40, 10))
    tk.Label(left_panel, text="Login to Your Account", 
             font=("Arial", 10), bg="#FFFFFF", fg="#7F8C8D").pack(pady=(0, 30))

    tk.Label(left_panel, text="Username:", font=("Arial", 11), bg="#FFFFFF").pack(anchor=tk.W, padx=50)
    entry_user = tk.Entry(left_panel, font=("Arial", 11), width=30, relief=tk.SOLID, bd=1)
    entry_user.pack(pady=(5, 15), padx=50)

    tk.Label(left_panel, text="Password:", font=("Arial", 11), bg="#FFFFFF").pack(anchor=tk.W, padx=50)
    entry_pass = tk.Entry(left_panel, show="*", font=("Arial", 11), width=30, relief=tk.SOLID, bd=1)
    entry_pass.pack(pady=(5, 20), padx=50)

    tk.Button(left_panel, text="Login", command=login, bg="#2196F3", fg="white", 
              font=("Arial", 12, "bold"), padx=30, pady=8, cursor="hand2", 
              relief=tk.FLAT).pack(pady=10)

    tk.Label(left_panel, text="Demo Credentials:\nAdmin: admin / admin123\nUser: user1 / user123", 
             font=("Arial", 8), bg="#FFFFFF", fg="#95A5A6").pack(pady=(15, 10))

    # Right Panel - Registration Form
    right_panel = tk.Frame(root, bg="#2C3E50", relief=tk.RAISED, bd=1)
    right_panel.place(relx=0.5, rely=0, relwidth=0.5, relheight=1)

    tk.Label(right_panel, text="📝 New User Registration", 
             font=("Arial", 18, "bold"), bg="#2C3E50", fg="white").pack(pady=(30, 10))
    tk.Label(right_panel, text="Create your account", 
             font=("Arial", 10), bg="#2C3E50", fg="#ECF0F1").pack(pady=(0, 20))

    # Registration Form
    reg_frame = tk.Frame(right_panel, bg="#2C3E50")
    reg_frame.pack(pady=10, padx=30)

    # Full Name
    tk.Label(reg_frame, text="Full Name:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=0, column=0, sticky=tk.W, pady=5, padx=5)
    reg_name = tk.Entry(reg_frame, font=("Arial", 10), width=28, relief=tk.SOLID, bd=1)
    reg_name.grid(row=0, column=1, pady=5, padx=5)

    # Email
    tk.Label(reg_frame, text="Email:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=1, column=0, sticky=tk.W, pady=5, padx=5)
    reg_email = tk.Entry(reg_frame, font=("Arial", 10), width=28, relief=tk.SOLID, bd=1)
    reg_email.grid(row=1, column=1, pady=5, padx=5)

    # Phone
    tk.Label(reg_frame, text="Phone:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=2, column=0, sticky=tk.W, pady=5, padx=5)
    reg_phone = tk.Entry(reg_frame, font=("Arial", 10), width=28, relief=tk.SOLID, bd=1)
    reg_phone.grid(row=2, column=1, pady=5, padx=5)

    # Username
    tk.Label(reg_frame, text="Username:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=3, column=0, sticky=tk.W, pady=5, padx=5)
    reg_username = tk.Entry(reg_frame, font=("Arial", 10), width=28, relief=tk.SOLID, bd=1)
    reg_username.grid(row=3, column=1, pady=5, padx=5)

    # Password
    tk.Label(reg_frame, text="Password:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=4, column=0, sticky=tk.W, pady=5, padx=5)
    reg_password = tk.Entry(reg_frame, show="*", font=("Arial", 10), width=28, relief=tk.SOLID, bd=1)
    reg_password.grid(row=4, column=1, pady=5, padx=5)

    # Confirm Password
    tk.Label(reg_frame, text="Confirm Password:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=5, column=0, sticky=tk.W, pady=5, padx=5)
    reg_confirm = tk.Entry(reg_frame, show="*", font=("Arial", 10), width=28, relief=tk.SOLID, bd=1)
    reg_confirm.grid(row=5, column=1, pady=5, padx=5)

    # Address
    tk.Label(reg_frame, text="Address:", font=("Arial", 10), bg="#2C3E50", fg="white").grid(row=6, column=0, sticky=tk.W, pady=5, padx=5)
    reg_address = tk.Text(reg_frame, height=3, width=28, font=("Arial", 10), relief=tk.SOLID, bd=1)
    reg_address.grid(row=6, column=1, pady=5, padx=5)

    def register_user():
        # Get values
        name = reg_name.get().strip()
        email = reg_email.get().strip()
        phone = reg_phone.get().strip()
        username = reg_username.get().strip()
        password = reg_password.get().strip()
        confirm = reg_confirm.get().strip()
        address = reg_address.get("1.0", tk.END).strip()

        # Validation
        if not all([name, email, phone, username, password, address]):
            messagebox.showerror("Error", "Please fill all fields")
            return

        if password != confirm:
            messagebox.showerror("Error", "Passwords do not match")
            return

        if len(password) < 6:
            messagebox.showerror("Error", "Password must be at least 6 characters")
            return

        # Email validation
        if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
            messagebox.showerror("Error", "Invalid email address")
            return

        # Phone validation
        if not phone.isdigit() or len(phone) < 10:
            messagebox.showerror("Error", "Please enter a valid phone number (minimum 10 digits)")
            return

        try:
            # Check if username already exists
            cursor.execute("SELECT username FROM users_login WHERE username=%s", (username,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Username already exists! Please choose another.")
                return
            
            # Check if email already exists
            cursor.execute("SELECT email FROM users_login WHERE email=%s", (email,))
            if cursor.fetchone():
                messagebox.showerror("Error", "Email already registered! Please use another email.")
                return

            # Register user (role = 'user' by default)
            cursor.execute("INSERT INTO users_login (username, password, role, email) VALUES (%s, %s, %s, %s)",
                          (username, password, "user", email))
            conn.commit()

            # Also add to consumers table
            cursor.execute("INSERT INTO consumers (name, address, phone, email) VALUES (%s, %s, %s, %s)",
                          (name, address, phone, email))
            conn.commit()

            messagebox.showinfo("Success", f"Registration Successful!\n\nWelcome {name}!\nYour Email: {email}\nUsername: {username}\n\nYou can now login with your credentials.")
            
            # Clear registration form
            reg_name.delete(0, tk.END)
            reg_email.delete(0, tk.END)
            reg_phone.delete(0, tk.END)
            reg_username.delete(0, tk.END)
            reg_password.delete(0, tk.END)
            reg_confirm.delete(0, tk.END)
            reg_address.delete("1.0", tk.END)

        except Exception as e:
            messagebox.showerror("Error", f"Registration failed: {e}")

    tk.Button(right_panel, text="Register Now", command=register_user, bg="#4CAF50", 
              fg="white", font=("Arial", 12, "bold"), padx=30, pady=8, 
              cursor="hand2", relief=tk.FLAT).pack(pady=20)

    tk.Label(right_panel, text="By registering, you agree to our Terms & Conditions", 
             font=("Arial", 8), bg="#2C3E50", fg="#ECF0F1").pack(pady=(10, 20))

    root.mainloop()

def login():
    username = entry_user.get().strip()
    password = entry_pass.get().strip()

    if not username or not password:
        messagebox.showerror("Error", "Please enter both username and password")
        return

    try:
        query = "SELECT role FROM users_login WHERE username=%s AND password=%s"
        cursor.execute(query, (username, password))
        result = cursor.fetchone()

        if result:
            role = result[0]
            # Get user email for display
            cursor.execute("SELECT email FROM users_login WHERE username=%s", (username,))
            email_result = cursor.fetchone()
            user_email = email_result[0] if email_result else "No email"
            
            root.destroy()
            if role == "admin":
                admin_dashboard()
            else:
                user_dashboard(username, user_email)
        else:
            messagebox.showerror("Error", "Invalid Username or Password")
    except Exception as e:
        print("Login Error:", e)
        messagebox.showerror("Error", "Login failed")

def generate_bill_id():
    """Generate a unique bill ID"""
    return f"BILL{datetime.now().strftime('%Y%m%d%H%M%S')}{random.randint(100, 999)}"

def user_dashboard(username, user_email):
    user_win = tk.Tk()
    user_win.title("User Dashboard - Water Supply System")
    user_win.geometry("1300x700")
    user_win.configure(bg="#F0F4F8")
    center_window(user_win, 1300, 700)

    # Header
    header_frame = tk.Frame(user_win, bg="#2C3E50", height=70)
    header_frame.pack(fill=tk.X)
    header_frame.pack_propagate(False)

    tk.Label(header_frame, text="💧 Water Supply Management System", 
             font=("Arial", 16, "bold"), bg="#2C3E50", fg="white").pack(side=tk.LEFT, padx=20)
    
    # User info with email
    user_info = f"Welcome, {username} | 📧 {user_email}"
    tk.Label(header_frame, text=user_info, 
             font=("Arial", 10), bg="#2C3E50", fg="#ECF0F1").pack(side=tk.LEFT, padx=20)
    
    logout_btn = tk.Button(header_frame, text="🚪 Logout", command=lambda: logout(user_win), 
                          bg="#E74C3C", fg="white", font=("Arial", 10, "bold"),
                          padx=15, pady=5, cursor="hand2", relief=tk.FLAT)
    logout_btn.pack(side=tk.RIGHT, padx=20)

    # Main content with sidebar navigation
    main_container = tk.Frame(user_win, bg="#F0F4F8")
    main_container.pack(fill=tk.BOTH, expand=True)

    # Sidebar Navigation
    sidebar = tk.Frame(main_container, bg="#34495E", width=250)
    sidebar.pack(side=tk.LEFT, fill=tk.Y)
    sidebar.pack_propagate(False)

    tk.Label(sidebar, text="📋 MENU", font=("Arial", 14, "bold"), 
             bg="#34495E", fg="white").pack(pady=(20, 10))

    # Navigation Buttons
    nav_buttons = {}
    nav_items = [
        ("🏠 Dashboard", "dashboard"),
        ("📝 Apply Connection", "apply"),
        ("💰 Request Bill", "bill_request"),
        ("💳 Pay Bill", "pay"),
        ("📊 View Bills", "view_bills"),
        ("📞 Register Complaint", "complaint"),
        ("📋 Complaint Status", "complaint_status"),
        ("👤 My Profile", "profile")
    ]

    for text, page in nav_items:
        btn = tk.Button(sidebar, text=text, font=("Arial", 11), 
                       bg="#34495E", fg="white", bd=0, anchor="w", padx=20,
                       cursor="hand2", activebackground="#2C3E50",
                       command=lambda p=page: show_user_page(p, content_frame))
        btn.pack(fill=tk.X, pady=5)
        nav_buttons[page] = btn

    # Content Frame
    content_frame = tk.Frame(main_container, bg="#F0F4F8")
    content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=20)

    def show_user_page(page, frame):
        # Clear frame
        for widget in frame.winfo_children():
            widget.destroy()
        
        if page == "dashboard":
            show_user_dashboard(frame, username, user_email)
        elif page == "apply":
            show_apply_connection(frame)
        elif page == "bill_request":
            show_bill_request(frame)
        elif page == "pay":
            show_pay_bill(frame)
        elif page == "view_bills":
            show_view_bills(frame)
        elif page == "complaint":
            show_register_complaint(frame)
        elif page == "complaint_status":
            show_complaint_status(frame)
        elif page == "profile":
            show_user_profile(frame, username, user_email)

    def show_user_dashboard(frame, username, user_email):
        # Dashboard with statistics
        tk.Label(frame, text=f"Welcome Back, {username}!", 
                font=("Arial", 24, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        tk.Label(frame, text=f"Email: {user_email}", 
                font=("Arial", 12), bg="#F0F4F8", fg="#7F8C8D").pack(pady=(0, 20))
        
        # Get user statistics
        try:
            cursor.execute("SELECT COUNT(*) FROM consumers WHERE email=%s", (user_email,))
            user_connections = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM billing WHERE consumer_id IN (SELECT consumer_id FROM consumers WHERE email=%s) AND status='Unpaid'", (user_email,))
            pending_bills = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM complaints WHERE consumer_id IN (SELECT consumer_id FROM consumers WHERE email=%s) AND status='Pending'", (user_email,))
            pending_complaints = cursor.fetchone()[0]
            
            stats_frame = tk.Frame(frame, bg="#F0F4F8")
            stats_frame.pack(pady=40)
            
            stats = [
                ("📋 Active Connections", user_connections, "#3498DB"),
                ("💰 Pending Bills", pending_bills, "#E74C3C"),
                ("📞 Pending Complaints", pending_complaints, "#F39C12")
            ]
            
            for i, (title, value, color) in enumerate(stats):
                card = tk.Frame(stats_frame, bg="white", relief=tk.RAISED, bd=1)
                card.grid(row=0, column=i, padx=15, pady=10, ipadx=30, ipady=20)
                tk.Label(card, text=title, font=("Arial", 12), bg="white", fg="#7F8C8D").pack()
                tk.Label(card, text=str(value), font=("Arial", 28, "bold"), bg="white", fg=color).pack()
                
        except Exception as e:
            print("Error:", e)

    def show_user_profile(frame, username, user_email):
        tk.Label(frame, text="👤 My Profile", 
                font=("Arial", 24, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        try:
            # Get user details
            cursor.execute("SELECT username, email, role FROM users_login WHERE username=%s", (username,))
            user_data = cursor.fetchone()
            
            cursor.execute("SELECT name, address, phone, email, registration_date FROM consumers WHERE email=%s", (user_email,))
            consumer_data = cursor.fetchone()
            
            profile_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
            profile_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
            
            profile_text = f"""
            📋 USER INFORMATION
            ═══════════════════════════════════════
            
            🔐 ACCOUNT DETAILS:
            • Username: {user_data[0] if user_data else 'N/A'}
            • Email: {user_data[1] if user_data else 'N/A'}
            • Role: {user_data[2] if user_data else 'N/A'}
            
            👤 PERSONAL INFORMATION:
            • Full Name: {consumer_data[0] if consumer_data else 'N/A'}
            • Phone: {consumer_data[2] if consumer_data else 'N/A'}
            • Email: {consumer_data[3] if consumer_data else 'N/A'}
            • Address: {consumer_data[1] if consumer_data else 'N/A'}
            • Member Since: {consumer_data[4] if consumer_data else 'N/A'}
            
            ═══════════════════════════════════════
            """
            
            profile_label = tk.Label(profile_frame, text=profile_text, font=("Courier", 11), 
                                     bg="white", fg="#2C3E50", justify=tk.LEFT)
            profile_label.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to load profile: {e}")

    def show_apply_connection(frame):
        tk.Label(frame, text="📝 Apply for New Water Connection", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        form_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
        form_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
        
        fields = [
            ("Full Name:", tk.Entry, 0),
            ("Email:", tk.Entry, 1),
            ("Phone Number:", tk.Entry, 2),
            ("Address:", tk.Text, 3)
        ]
        
        entries = {}
        
        for label, widget_type, row in fields:
            tk.Label(form_frame, text=label, font=("Arial", 11), bg="white").grid(row=row, column=0, sticky=tk.W, padx=20, pady=10)
            if widget_type == tk.Entry:
                entry = tk.Entry(form_frame, font=("Arial", 11), width=40, relief=tk.SOLID, bd=1)
                entry.grid(row=row, column=1, padx=20, pady=10)
                entries[label] = entry
            else:
                text_widget = tk.Text(form_frame, height=4, width=40, font=("Arial", 11), relief=tk.SOLID, bd=1)
                text_widget.grid(row=row, column=1, padx=20, pady=10)
                entries[label] = text_widget
        
        def submit_application():
            try:
                name = entries["Full Name:"].get().strip()
                email = entries["Email:"].get().strip()
                phone = entries["Phone Number:"].get().strip()
                address = entries["Address:"].get("1.0", tk.END).strip()
                
                if not all([name, email, phone, address]):
                    messagebox.showerror("Error", "Please fill all required fields")
                    return
                
                # Email validation
                if not re.match(r"[^@]+@[^@]+\.[^@]+", email):
                    messagebox.showerror("Error", "Invalid email address")
                    return
                
                cursor.execute("INSERT INTO consumers (name, address, phone, email) VALUES (%s, %s, %s, %s)", 
                              (name, address, phone, email))
                conn.commit()
                
                messagebox.showinfo("Success", "Connection application submitted successfully!\nYour Consumer ID will be generated.")
                
                # Clear fields
                for key, entry in entries.items():
                    if isinstance(entry, tk.Entry):
                        entry.delete(0, tk.END)
                    else:
                        entry.delete("1.0", tk.END)
                        
            except Exception as e:
                messagebox.showerror("Error", f"Failed to submit: {e}")
        
        tk.Button(form_frame, text="Submit Application", command=submit_application,
                 bg="#4CAF50", fg="white", font=("Arial", 12, "bold"),
                 padx=30, pady=10, cursor="hand2").grid(row=4, column=0, columnspan=2, pady=20)

    def show_bill_request(frame):
        tk.Label(frame, text="💰 Request New Bill (₹5 per Liter)", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        form_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
        form_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
        
        tk.Label(form_frame, text="Consumer ID:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=20, pady=15, sticky=tk.W)
        consumer_id_entry = tk.Entry(form_frame, font=("Arial", 12), width=30, relief=tk.SOLID, bd=1)
        consumer_id_entry.grid(row=0, column=1, padx=20, pady=15)
        
        tk.Label(form_frame, text="Email ID:", font=("Arial", 12), bg="white").grid(row=1, column=0, padx=20, pady=15, sticky=tk.W)
        email_entry = tk.Entry(form_frame, font=("Arial", 12), width=30, relief=tk.SOLID, bd=1)
        email_entry.grid(row=1, column=1, padx=20, pady=15)
        
        tk.Label(form_frame, text="Units Consumed (Liters):", font=("Arial", 12), bg="white").grid(row=2, column=0, padx=20, pady=15, sticky=tk.W)
        units_entry = tk.Entry(form_frame, font=("Arial", 12), width=30, relief=tk.SOLID, bd=1)
        units_entry.grid(row=2, column=1, padx=20, pady=15)
        
        def calculate_and_request():
            try:
                consumer_id = consumer_id_entry.get().strip()
                email = email_entry.get().strip()
                units = float(units_entry.get().strip())
                
                if not consumer_id or not email or units <= 0:
                    messagebox.showerror("Error", "Please enter valid Consumer ID, Email and Units")
                    return
                
                amount = units * 5  # ₹5 per liter
                bill_id = generate_bill_id()
                
                cursor.execute("""
                    INSERT INTO billing (bill_id, consumer_id, amount, status, due_date, units_consumed) 
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (bill_id, consumer_id, amount, "Unpaid", datetime.now().strftime("%Y-%m-%d"), units))
                conn.commit()
                
                messagebox.showinfo("Success", f"Bill Generated Successfully!\n\nBill ID: {bill_id}\nEmail: {email}\nUnits: {units} Liters\nAmount: ₹{amount:.2f}\nRate: ₹5 per liter\n\nBill will be sent to your email.")
                
                consumer_id_entry.delete(0, tk.END)
                email_entry.delete(0, tk.END)
                units_entry.delete(0, tk.END)
                
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers")
            except Exception as e:
                messagebox.showerror("Error", f"Failed to generate bill: {e}")
        
        tk.Button(form_frame, text="Generate Bill", command=calculate_and_request,
                 bg="#2196F3", fg="white", font=("Arial", 12, "bold"),
                 padx=30, pady=10, cursor="hand2").grid(row=3, column=0, columnspan=2, pady=20)

    def show_pay_bill(frame):
        tk.Label(frame, text="💳 Pay Bill", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        form_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
        form_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
        
        tk.Label(form_frame, text="Bill ID:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=20, pady=15, sticky=tk.W)
        bill_id_entry = tk.Entry(form_frame, font=("Arial", 12), width=30, relief=tk.SOLID, bd=1)
        bill_id_entry.grid(row=0, column=1, padx=20, pady=15)
        
        tk.Label(form_frame, text="Email (for receipt):", font=("Arial", 12), bg="white").grid(row=1, column=0, padx=20, pady=15, sticky=tk.W)
        email_entry = tk.Entry(form_frame, font=("Arial", 12), width=30, relief=tk.SOLID, bd=1)
        email_entry.grid(row=1, column=1, padx=20, pady=15)
        
        def process_payment():
            try:
                bill_id = bill_id_entry.get().strip()
                email = email_entry.get().strip()
                
                if not bill_id:
                    messagebox.showerror("Error", "Please enter Bill ID")
                    return
                
                # Get bill details
                cursor.execute("SELECT amount, status FROM billing WHERE bill_id=%s", (bill_id,))
                result = cursor.fetchone()
                
                if not result:
                    messagebox.showerror("Error", "Bill ID not found")
                    return
                
                amount, status = result
                
                if status == "Paid":
                    messagebox.showinfo("Info", "This bill has already been paid")
                    return
                
                if messagebox.askyesno("Confirm Payment", f"Confirm payment of ₹{amount:.2f} for Bill {bill_id}?"):
                    cursor.execute("UPDATE billing SET status='Paid', payment_date=%s WHERE bill_id=%s", 
                                  (datetime.now().strftime("%Y-%m-%d"), bill_id))
                    conn.commit()
                    
                    receipt_msg = f"Payment Successful!\nBill #{bill_id}\nAmount: ₹{amount:.2f}\n"
                    if email:
                        receipt_msg += f"Receipt sent to: {email}"
                    else:
                        receipt_msg += "No email provided for receipt"
                    
                    messagebox.showinfo("Success", receipt_msg)
                    bill_id_entry.delete(0, tk.END)
                    email_entry.delete(0, tk.END)
                    
            except Exception as e:
                messagebox.showerror("Error", f"Payment failed: {e}")
        
        tk.Button(form_frame, text="Pay Now", command=process_payment,
                 bg="#4CAF50", fg="white", font=("Arial", 12, "bold"),
                 padx=30, pady=10, cursor="hand2").grid(row=2, column=0, columnspan=2, pady=20)

    def show_view_bills(frame):
        tk.Label(frame, text="📊 My Bills", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        # Treeview for bills
        tree_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
        tree_frame.pack(pady=20, padx=20, fill=tk.BOTH, expand=True)
        
        columns = ("Bill ID", "Consumer ID", "Units (Liters)", "Amount (₹)", "Status", "Due Date", "Payment Date")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
        
        # Search frame
        search_frame = tk.Frame(frame, bg="#F0F4F8")
        search_frame.pack(pady=10)
        
        tk.Label(search_frame, text="Consumer ID:", font=("Arial", 11), bg="#F0F4F8").pack(side=tk.LEFT, padx=5)
        search_entry = tk.Entry(search_frame, font=("Arial", 11), width=20, relief=tk.SOLID, bd=1)
        search_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(search_frame, text="Email:", font=("Arial", 11), bg="#F0F4F8").pack(side=tk.LEFT, padx=5)
        email_search = tk.Entry(search_frame, font=("Arial", 11), width=20, relief=tk.SOLID, bd=1)
        email_search.pack(side=tk.LEFT, padx=5)
        
        def load_bills():
            for item in tree.get_children():
                tree.delete(item)
            try:
                cid = search_entry.get().strip()
                email = email_search.get().strip()
                
                if cid:
                    cursor.execute("SELECT bill_id, consumer_id, units_consumed, amount, status, due_date, payment_date FROM billing WHERE consumer_id=%s ORDER BY bill_id DESC", (cid,))
                elif email:
                    cursor.execute("""
                        SELECT b.bill_id, b.consumer_id, b.units_consumed, b.amount, b.status, b.due_date, b.payment_date 
                        FROM billing b 
                        JOIN consumers c ON b.consumer_id = c.consumer_id 
                        WHERE c.email=%s 
                        ORDER BY b.bill_id DESC
                    """, (email,))
                else:
                    cursor.execute("SELECT bill_id, consumer_id, units_consumed, amount, status, due_date, payment_date FROM billing ORDER BY bill_id DESC")
                
                for row in cursor.fetchall():
                    tree.insert("", tk.END, values=row)
            except Exception as e:
                messagebox.showerror("Error", f"Failed to load bills: {e}")
        
        tk.Button(search_frame, text="Search by ID", command=load_bills,
                 bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(search_frame, text="Search by Email", command=load_bills,
                 bg="#9C27B0", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(search_frame, text="Show All", command=load_bills,
                 bg="#FF9800", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        load_bills()

    def show_register_complaint(frame):
        tk.Label(frame, text="📞 Register Complaint", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        form_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
        form_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
        
        tk.Label(form_frame, text="Consumer ID:", font=("Arial", 12), bg="white").grid(row=0, column=0, padx=20, pady=15, sticky=tk.W)
        cid_entry = tk.Entry(form_frame, font=("Arial", 12), width=40, relief=tk.SOLID, bd=1)
        cid_entry.grid(row=0, column=1, padx=20, pady=15)
        
        tk.Label(form_frame, text="Email:", font=("Arial", 12), bg="white").grid(row=1, column=0, padx=20, pady=15, sticky=tk.W)
        email_entry = tk.Entry(form_frame, font=("Arial", 12), width=40, relief=tk.SOLID, bd=1)
        email_entry.grid(row=1, column=1, padx=20, pady=15)
        
        tk.Label(form_frame, text="Complaint Details:", font=("Arial", 12), bg="white").grid(row=2, column=0, padx=20, pady=15, sticky=tk.W)
        complaint_text = tk.Text(form_frame, height=5, width=40, font=("Arial", 11), relief=tk.SOLID, bd=1)
        complaint_text.grid(row=2, column=1, padx=20, pady=15)
        
        def submit_complaint():
            try:
                cid = cid_entry.get().strip()
                email = email_entry.get().strip()
                complaint = complaint_text.get("1.0", tk.END).strip()
                
                if not cid or not complaint:
                    messagebox.showerror("Error", "Please fill Consumer ID and Complaint")
                    return
                
                cursor.execute("INSERT INTO complaints (consumer_id, complaint, status, date) VALUES (%s, %s, %s, %s)", 
                              (cid, complaint, "Pending", datetime.now().strftime("%Y-%m-%d %H:%M:%S")))
                conn.commit()
                
                msg = "Complaint registered successfully!"
                if email:
                    msg += f"\nConfirmation sent to: {email}"
                
                messagebox.showinfo("Success", msg)
                cid_entry.delete(0, tk.END)
                email_entry.delete(0, tk.END)
                complaint_text.delete("1.0", tk.END)
                
            except Exception as e:
                messagebox.showerror("Error", f"Failed to register: {e}")
        
        tk.Button(form_frame, text="Submit Complaint", command=submit_complaint,
                 bg="#FF9800", fg="white", font=("Arial", 12, "bold"),
                 padx=30, pady=10, cursor="hand2").grid(row=3, column=0, columnspan=2, pady=20)

    def show_complaint_status(frame):
        tk.Label(frame, text="📋 Complaint Status", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        search_frame = tk.Frame(frame, bg="#F0F4F8")
        search_frame.pack(pady=20)
        
        tk.Label(search_frame, text="Consumer ID:", font=("Arial", 12), bg="#F0F4F8").pack(side=tk.LEFT, padx=10)
        search_entry = tk.Entry(search_frame, font=("Arial", 12), width=20, relief=tk.SOLID, bd=1)
        search_entry.pack(side=tk.LEFT, padx=10)
        
        tk.Label(search_frame, text="OR Email:", font=("Arial", 12), bg="#F0F4F8").pack(side=tk.LEFT, padx=10)
        email_search = tk.Entry(search_frame, font=("Arial", 12), width=25, relief=tk.SOLID, bd=1)
        email_search.pack(side=tk.LEFT, padx=10)
        
        result_frame = tk.Frame(frame, bg="white", relief=tk.RAISED, bd=1)
        result_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
        
        result_text = tk.Text(result_frame, height=15, width=80, font=("Arial", 11), relief=tk.FLAT)
        result_text.pack(padx=10, pady=10, fill=tk.BOTH, expand=True)
        
        def check_status():
            try:
                cid = search_entry.get().strip()
                email = email_search.get().strip()
                
                if not cid and not email:
                    messagebox.showerror("Error", "Please enter Consumer ID or Email")
                    return
                
                if cid:
                    cursor.execute("SELECT complaint_id, complaint, status, date FROM complaints WHERE consumer_id=%s ORDER BY date DESC", (cid,))
                else:
                    cursor.execute("""
                        SELECT c.complaint_id, c.consumer_id, c.complaint, c.status, c.date 
                        FROM complaints c 
                        JOIN consumers con ON c.consumer_id = con.consumer_id 
                        WHERE con.email=%s 
                        ORDER BY c.date DESC
                    """, (email,))
                
                data = cursor.fetchall()
                
                result_text.delete("1.0", tk.END)
                
                if data:
                    result_text.insert(tk.END, "📋 YOUR COMPLAINTS\n")
                    result_text.insert(tk.END, "="*50 + "\n\n")
                    for row in data:
                        result_text.insert(tk.END, f"Complaint ID: {row[0]}\n")
                        result_text.insert(tk.END, f"Consumer ID: {row[1]}\n")
                        result_text.insert(tk.END, f"Complaint: {row[2]}\n")
                        status_symbol = "✅" if row[3] == "Resolved" else "⏳"
                        result_text.insert(tk.END, f"Status: {status_symbol} {row[3]}\n")
                        result_text.insert(tk.END, f"Date: {row[4]}\n")
                        result_text.insert(tk.END, "-"*50 + "\n\n")
                else:
                    result_text.insert(tk.END, "No complaints found for this Consumer ID/Email")
                    
            except Exception as e:
                messagebox.showerror("Error", f"Failed to fetch: {e}")
        
        tk.Button(search_frame, text="Check Status", command=check_status,
                 bg="#9C27B0", fg="white", font=("Arial", 11, "bold"),
                 padx=20, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=10)

    # Show dashboard by default
    show_user_page("dashboard", content_frame)
    user_win.mainloop()

def admin_dashboard():
    admin_win = tk.Tk()
    admin_win.title("Admin Dashboard - Water Supply System")
    admin_win.geometry("1300x700")
    admin_win.configure(bg="#F0F4F8")
    center_window(admin_win, 1300, 700)

    # Header
    header_frame = tk.Frame(admin_win, bg="#2C3E50", height=70)
    header_frame.pack(fill=tk.X)
    header_frame.pack_propagate(False)

    tk.Label(header_frame, text="💧 Water Supply Management System - Admin Panel", 
             font=("Arial", 16, "bold"), bg="#2C3E50", fg="white").pack(side=tk.LEFT, padx=20)
    
    logout_btn = tk.Button(header_frame, text="🚪 Logout", command=lambda: logout(admin_win), 
                          bg="#E74C3C", fg="white", font=("Arial", 10, "bold"),
                          padx=15, pady=5, cursor="hand2", relief=tk.FLAT)
    logout_btn.pack(side=tk.RIGHT, padx=20)

    # Main content with sidebar
    main_container = tk.Frame(admin_win, bg="#F0F4F8")
    main_container.pack(fill=tk.BOTH, expand=True)

    # Sidebar Navigation
    sidebar = tk.Frame(main_container, bg="#34495E", width=250)
    sidebar.pack(side=tk.LEFT, fill=tk.Y)
    sidebar.pack_propagate(False)

    tk.Label(sidebar, text="🔧 ADMIN MENU", font=("Arial", 14, "bold"), 
             bg="#34495E", fg="white").pack(pady=(20, 10))

    # Content Frame
    content_frame = tk.Frame(main_container, bg="#F0F4F8")
    content_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=20, pady=20)

    def show_admin_page(page):
        for widget in content_frame.winfo_children():
            widget.destroy()
        
        if page == "dashboard":
            show_admin_dashboard()
        elif page == "users":
            show_user_management()
        elif page == "bills":
            show_bill_management()
        elif page == "complaints":
            show_complaint_management()
        elif page == "reports":
            show_reports()

    # Navigation Buttons
    nav_items = [
        ("📊 Dashboard", "dashboard"),
        ("👥 User Management", "users"),
        ("💰 Bill Management", "bills"),
        ("📞 Complaint Management", "complaints"),
        ("📈 Reports", "reports")
    ]

    for text, page in nav_items:
        btn = tk.Button(sidebar, text=text, font=("Arial", 11), 
                       bg="#34495E", fg="white", bd=0, anchor="w", padx=20,
                       cursor="hand2", activebackground="#2C3E50",
                       command=lambda p=page: show_admin_page(p))
        btn.pack(fill=tk.X, pady=5)

    def show_admin_dashboard():
        tk.Label(content_frame, text="Admin Dashboard", 
                font=("Arial", 24, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        try:
            cursor.execute("SELECT COUNT(*) FROM consumers")
            total_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM billing WHERE status='Unpaid'")
            pending_bills = cursor.fetchone()[0]
            
            cursor.execute("SELECT SUM(amount) FROM billing WHERE status='Paid'")
            total_revenue = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT COUNT(*) FROM complaints WHERE status='Pending'")
            pending_complaints = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM billing")
            total_bills = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users_login WHERE role='user'")
            total_registered_users = cursor.fetchone()[0]
            
            stats_frame = tk.Frame(content_frame, bg="#F0F4F8")
            stats_frame.pack(pady=40)
            
            stats = [
                ("👥 Total Consumers", total_users, "#3498DB"),
                ("📝 Registered Users", total_registered_users, "#27AE60"),
                ("💰 Pending Bills", pending_bills, "#E74C3C"),
                ("💵 Total Revenue", f"₹{total_revenue:,.2f}", "#27AE60"),
                ("📞 Pending Complaints", pending_complaints, "#F39C12"),
                ("📄 Total Bills", total_bills, "#9B59B6")
            ]
            
            for i, (title, value, color) in enumerate(stats):
                card = tk.Frame(stats_frame, bg="white", relief=tk.RAISED, bd=1)
                card.grid(row=i//3, column=i%3, padx=15, pady=10, ipadx=30, ipady=20)
                tk.Label(card, text=title, font=("Arial", 12), bg="white", fg="#7F8C8D").pack()
                tk.Label(card, text=str(value), font=("Arial", 22, "bold"), bg="white", fg=color).pack()
                
        except Exception as e:
            print("Error:", e)

    def show_user_management():
        tk.Label(content_frame, text="👥 User Management", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=10)
        
        # Treeview for users
        tree_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=1)
        tree_frame.pack(pady=10, fill=tk.BOTH, expand=True)
        
        columns = ("ID", "Name", "Address", "Phone", "Email", "Registration Date")
        tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            tree.heading(col, text=col)
            tree.column(col, width=130)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=tree.yview)
        tree.configure(yscrollcommand=scrollbar.set)
        tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
        
        def refresh_users():
            for item in tree.get_children():
                tree.delete(item)
            try:
                cursor.execute("SELECT consumer_id, name, address, phone, email, registration_date FROM consumers ORDER BY consumer_id DESC")
                for row in cursor.fetchall():
                    tree.insert("", tk.END, values=row)
            except Exception as e:
                print("Error:", e)
        
        # Control frame
        control_frame = tk.Frame(content_frame, bg="#F0F4F8")
        control_frame.pack(pady=10)
        
        tk.Label(control_frame, text="Consumer ID:", font=("Arial", 11), bg="#F0F4F8").pack(side=tk.LEFT, padx=5)
        del_entry = tk.Entry(control_frame, font=("Arial", 11), width=15, relief=tk.SOLID, bd=1)
        del_entry.pack(side=tk.LEFT, padx=5)
        
        tk.Label(control_frame, text="Email:", font=("Arial", 11), bg="#F0F4F8").pack(side=tk.LEFT, padx=5)
        email_del_entry = tk.Entry(control_frame, font=("Arial", 11), width=20, relief=tk.SOLID, bd=1)
        email_del_entry.pack(side=tk.LEFT, padx=5)
        
        def delete_user():
            try:
                cid = del_entry.get().strip()
                email = email_del_entry.get().strip()
                
                if not cid and not email:
                    messagebox.showerror("Error", "Please enter Consumer ID or Email")
                    return
                
                if cid:
                    cursor.execute("DELETE FROM consumers WHERE consumer_id=%s", (cid,))
                else:
                    cursor.execute("DELETE FROM consumers WHERE email=%s", (email,))
                    
                conn.commit()
                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", "User deleted successfully!")
                    del_entry.delete(0, tk.END)
                    email_del_entry.delete(0, tk.END)
                    refresh_users()
                else:
                    messagebox.showerror("Error", "User not found")
            except Exception as e:
                messagebox.showerror("Error", f"Delete failed: {e}")
        
        tk.Button(control_frame, text="Delete User", command=delete_user,
                 bg="#F44336", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="Refresh", command=refresh_users,
                 bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        refresh_users()

    def show_bill_management():
        tk.Label(content_frame, text="💰 Bill Management (₹5 per Liter)", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=10)
        
        # Generate bill frame
        gen_frame = tk.LabelFrame(content_frame, text="Generate New Bill", font=("Arial", 12, "bold"))
        gen_frame.pack(fill=tk.X, padx=20, pady=10)
        
        tk.Label(gen_frame, text="Consumer ID:", font=("Arial", 11)).grid(row=0, column=0, padx=10, pady=10)
        bill_cid_entry = tk.Entry(gen_frame, font=("Arial", 11), width=20, relief=tk.SOLID, bd=1)
        bill_cid_entry.grid(row=0, column=1, padx=10, pady=10)
        
        tk.Label(gen_frame, text="Email:", font=("Arial", 11)).grid(row=0, column=2, padx=10, pady=10)
        email_entry = tk.Entry(gen_frame, font=("Arial", 11), width=20, relief=tk.SOLID, bd=1)
        email_entry.grid(row=0, column=3, padx=10, pady=10)
        
        tk.Label(gen_frame, text="Units Consumed (Liters):", font=("Arial", 11)).grid(row=1, column=0, padx=10, pady=10)
        units_entry = tk.Entry(gen_frame, font=("Arial", 11), width=20, relief=tk.SOLID, bd=1)
        units_entry.grid(row=1, column=1, padx=10, pady=10)
        
        def generate_admin_bill():
            try:
                cid = bill_cid_entry.get().strip()
                email = email_entry.get().strip()
                units = float(units_entry.get().strip())
                
                if (not cid and not email) or units <= 0:
                    messagebox.showerror("Error", "Please enter Consumer ID/Email and valid Units")
                    return
                
                amount = units * 5
                bill_id = generate_bill_id()
                
                # Get consumer_id from email if provided
                if email and not cid:
                    cursor.execute("SELECT consumer_id FROM consumers WHERE email=%s", (email,))
                    result = cursor.fetchone()
                    if result:
                        cid = result[0]
                    else:
                        messagebox.showerror("Error", "Email not found")
                        return
                
                cursor.execute("""
                    INSERT INTO billing (bill_id, consumer_id, amount, status, due_date, units_consumed) 
                    VALUES (%s, %s, %s, %s, %s, %s)
                """, (bill_id, cid, amount, "Unpaid", datetime.now().strftime("%Y-%m-%d"), units))
                conn.commit()
                
                messagebox.showinfo("Success", f"Bill Generated!\nBill ID: {bill_id}\nConsumer ID: {cid}\nUnits: {units} Liters\nAmount: ₹{amount:.2f}")
                bill_cid_entry.delete(0, tk.END)
                email_entry.delete(0, tk.END)
                units_entry.delete(0, tk.END)
                refresh_bills()
            except ValueError:
                messagebox.showerror("Error", "Please enter valid numbers")
            except Exception as e:
                messagebox.showerror("Error", f"Failed: {e}")
        
        tk.Button(gen_frame, text="Generate Bill", command=generate_admin_bill,
                 bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                 padx=20, pady=5, cursor="hand2").grid(row=1, column=2, columnspan=2, padx=10, pady=10)
        
        # Bills list
        tk.Label(content_frame, text="All Bills", font=("Arial", 16, "bold"), 
                bg="#F0F4F8", fg="#2C3E50").pack(pady=10)
        
        tree_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=1)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        columns = ("Bill ID", "Consumer ID", "Units (Liters)", "Amount (₹)", "Status", "Due Date", "Payment Date")
        bill_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=12)
        
        for col in columns:
            bill_tree.heading(col, text=col)
            bill_tree.column(col, width=120)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=bill_tree.yview)
        bill_tree.configure(yscrollcommand=scrollbar.set)
        bill_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
        
        def refresh_bills():
            for item in bill_tree.get_children():
                bill_tree.delete(item)
            try:
                cursor.execute("SELECT bill_id, consumer_id, units_consumed, amount, status, due_date, payment_date FROM billing ORDER BY bill_id DESC")
                for row in cursor.fetchall():
                    bill_tree.insert("", tk.END, values=row)
            except Exception as e:
                print("Error:", e)
        
        refresh_bills()

    def show_complaint_management():
        tk.Label(content_frame, text="📞 Complaint Management", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=10)
        
        tree_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=1)
        tree_frame.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)
        
        columns = ("ID", "Consumer ID", "Complaint", "Status", "Date")
        comp_tree = ttk.Treeview(tree_frame, columns=columns, show="headings", height=15)
        
        for col in columns:
            comp_tree.heading(col, text=col)
            comp_tree.column(col, width=150)
        
        scrollbar = ttk.Scrollbar(tree_frame, orient=tk.VERTICAL, command=comp_tree.yview)
        comp_tree.configure(yscrollcommand=scrollbar.set)
        comp_tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=10, pady=10)
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10), pady=10)
        
        def refresh_complaints():
            for item in comp_tree.get_children():
                comp_tree.delete(item)
            try:
                cursor.execute("SELECT complaint_id, consumer_id, complaint, status, date FROM complaints ORDER BY complaint_id DESC")
                for row in cursor.fetchall():
                    comp_tree.insert("", tk.END, values=row)
            except Exception as e:
                print("Error:", e)
        
        control_frame = tk.Frame(content_frame, bg="#F0F4F8")
        control_frame.pack(pady=10)
        
        tk.Label(control_frame, text="Complaint ID:", font=("Arial", 11), bg="#F0F4F8").pack(side=tk.LEFT, padx=5)
        resolve_entry = tk.Entry(control_frame, font=("Arial", 11), width=15, relief=tk.SOLID, bd=1)
        resolve_entry.pack(side=tk.LEFT, padx=5)
        
        def resolve_complaint():
            try:
                comp_id = resolve_entry.get().strip()
                if not comp_id:
                    messagebox.showerror("Error", "Please enter Complaint ID")
                    return
                cursor.execute("UPDATE complaints SET status='Resolved' WHERE complaint_id=%s", (comp_id,))
                conn.commit()
                if cursor.rowcount > 0:
                    messagebox.showinfo("Success", "Complaint Resolved!")
                    resolve_entry.delete(0, tk.END)
                    refresh_complaints()
                else:
                    messagebox.showerror("Error", "Complaint ID not found")
            except Exception as e:
                messagebox.showerror("Error", f"Failed: {e}")
        
        tk.Button(control_frame, text="Mark as Resolved", command=resolve_complaint,
                 bg="#4CAF50", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        tk.Button(control_frame, text="Refresh", command=refresh_complaints,
                 bg="#2196F3", fg="white", font=("Arial", 10, "bold"),
                 padx=15, pady=5, cursor="hand2").pack(side=tk.LEFT, padx=5)
        
        refresh_complaints()

    def show_reports():
        tk.Label(content_frame, text="📈 Financial Reports", 
                font=("Arial", 20, "bold"), bg="#F0F4F8", fg="#2C3E50").pack(pady=20)
        
        try:
            # Get statistics
            cursor.execute("SELECT COUNT(*) FROM consumers")
            total_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM users_login WHERE role='user'")
            registered_users = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM billing WHERE status='Paid'")
            paid_bills = cursor.fetchone()[0]
            
            cursor.execute("SELECT COUNT(*) FROM billing WHERE status='Unpaid'")
            unpaid_bills = cursor.fetchone()[0]
            
            cursor.execute("SELECT SUM(amount) FROM billing WHERE status='Paid'")
            total_collected = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT SUM(amount) FROM billing WHERE status='Unpaid'")
            total_pending = cursor.fetchone()[0] or 0
            
            cursor.execute("SELECT SUM(units_consumed) FROM billing")
            total_units = cursor.fetchone()[0] or 0
            
            report_text = f"""
            📊 SYSTEM FINANCIAL REPORT
            ═══════════════════════════════════════
            
            📈 USAGE STATISTICS
            • Total Water Units Supplied: {total_units:,.2f} Liters
            • Average Bill Amount: ₹{(total_collected + total_pending) / max(1, (paid_bills + unpaid_bills)):.2f}
            
            💰 FINANCIAL SUMMARY
            • Total Revenue Collected: ₹{total_collected:,.2f}
            • Pending Payments: ₹{total_pending:,.2f}
            • Total Revenue (Expected): ₹{(total_collected + total_pending):,.2f}
            
            📋 BILLING SUMMARY
            • Paid Bills: {paid_bills}
            • Unpaid Bills: {unpaid_bills}
            • Total Bills Generated: {paid_bills + unpaid_bills}
            
            👥 USER STATISTICS
            • Total Registered Users: {registered_users}
            • Active Connections: {total_users}
            
            💧 WATER RATE: ₹5 per Liter
            ═══════════════════════════════════════
            """
            
            report_frame = tk.Frame(content_frame, bg="white", relief=tk.RAISED, bd=1)
            report_frame.pack(pady=20, padx=50, fill=tk.BOTH, expand=True)
            
            report_label = tk.Label(report_frame, text=report_text, font=("Courier", 11), 
                                   bg="white", fg="#2C3E50", justify=tk.LEFT)
            report_label.pack(padx=30, pady=30, fill=tk.BOTH, expand=True)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to generate report: {e}")

    # Show dashboard by default
    show_admin_page("dashboard")
    admin_win.mainloop()

# Start the application
if __name__ == "__main__":
    show_login()