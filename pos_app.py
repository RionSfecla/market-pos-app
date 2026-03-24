import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from PIL import Image, ImageTk
import os
import datetime
from tkinter import filedialog
import datetime  

PRODUCTS = {
   
    "5304000430276": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430283": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430252": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430245": {"name": "Jafa Leng Frutash", "price": 0.30},
    "3902634650552": {"name": "Vipa Onion i madh", "price": 1.20},
    "3902634650569": {"name": "Vipa Grill Chips", "price": 1.20},
    "3902634650637": {"name": "Vipa Classic", "price": 1.20},
    "3902634650118": {"name": "Vipa Paprika", "price": 1.20},
    "3902634650101": {"name": "Vipa Chillipepper", "price": 1.20},
    "3900386780046": {"name": "Uje i vogel Dea", "price": 0.30},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},

}

class POSApp:
    def __init__(self, root):
        self.root = root
        self.root.title("DPT NATYRA")
        self.root.geometry("1200x600")
        self.root.configure(bg="#f0f0f0")
        self.cart = {}

        # Event bindings
        self.root.bind("<Button-1>", self.focus_barcode_entry)
        self.root.bind("<Control-s>", lambda event: self.print_receipt())
        self.root.bind("b", lambda event: self.barcode_entry.focus_set())
        self.root.bind("+", lambda event: self.increase_quantity())

        # Header Section
        self.header_frame = tk.Frame(root, bg="#f0f0f0")
        self.header_frame.pack(side="top", fill="x", pady=10)

        # Logo
        self.logo_frame = tk.Frame(self.header_frame, bg="#f0f0f0")
        self.logo_frame.pack(side="left", padx=20)
        try:
            image = Image.open("natyralogo.png")
            image = image.resize((220, 170), Image.LANCZOS)
            self.logo = ImageTk.PhotoImage(image)
            self.logo_label = tk.Label(self.logo_frame, image=self.logo, bg="#f0f0f0")
            self.logo_label.pack()
        except:
            self.logo_label = tk.Label(self.logo_frame, text="LOGO", 
                                     font=("Arial", 16, "bold"), bg="#f0f0f0")
            self.logo_label.pack()

        # Title
        self.title_label = tk.Label(self.header_frame, text="LISTA E PRODUKTEVE", 
                                  font=("Arial", 24, "bold"), fg="red", bg="#f0f0f0")
        self.title_label.pack(side="left", padx=20)

        # Right Top Section
        self.right_top_frame = tk.Frame(self.header_frame, bg="#f0f0f0")
        self.right_top_frame.pack(side="right", padx=30)

        # Total Label
        self.total_label = tk.Label(self.right_top_frame, text="TOTAL: 0.00€", 
                                   font=("Arial", 46, "bold"), fg="darkgreen", bg="#f0f0f0")
        self.total_label.pack(anchor="e")

        # Barcode Section
        self.barcode_frame = tk.Frame(self.right_top_frame, bg="#f0f0f0")
        self.barcode_frame.pack(anchor="e")
        self.barcode_label = tk.Label(self.barcode_frame, text="Barkodi:", 
                                    font=("Arial", 18), bg="#f0f0f0")
        self.barcode_label.pack(side="left", padx=5)
        self.barcode_entry = tk.Entry(self.barcode_frame, font=("Arial", 20), width=20)
        self.barcode_entry.pack(side="left")
        self.barcode_entry.bind("<Return>", self.scan_barcode)
        self.barcode_entry.focus_set()

        # Main Content
        self.center_frame = tk.Frame(root, bg="#f0f0f0")
        self.center_frame.pack(pady=10, expand=True, fill="both")

        # Treeview Setup
        style = ttk.Style()
        style.configure("Treeview.Heading", font=("Arial", 20, "bold"))
        style.configure("Treeview", font=("Arial", 18), rowheight=50)
        self.tree = ttk.Treeview(self.center_frame, 
                               columns=("Barcode", "Name", "Price", "Quantity", "Total"), 
                               show="headings", height=8)
        self.tree.heading("Barcode", text="BARKODI")
        self.tree.heading("Name", text="EMËRTIMI")
        self.tree.heading("Price", text="ÇMIMI (€)")
        self.tree.heading("Quantity", text="SASIA")
        self.tree.heading("Total", text="TOTAL (€)")
        self.tree.column("Barcode", width=200, anchor="center")
        self.tree.column("Name", width=350, anchor="w")
        self.tree.column("Price", width=200, anchor="center")
        self.tree.column("Quantity", width=150, anchor="center")
        self.tree.column("Total", width=200, anchor="center")
        self.tree.pack(expand=True, fill="both", pady=10)
        self.tree.bind("<Double-1>", self.on_double_click)

        # Payment Section
        self.payment_frame = tk.Frame(root, bg="#f0f0f0")
        self.payment_frame.pack(pady=20)

        # Payment Button
        self.payment_button = tk.Button(
            self.payment_frame,
            text="PAGUAJ",
            font=("Arial", 18),
            bg="#4CAF50",
            fg="white",
            command=self.open_payment_dialog
        )
        self.payment_button.pack(side="left", padx=10)

        # Change Label
        self.change_label = tk.Label(
            self.payment_frame,
            text="Kthimi: 0.00€",
            font=("Arial", 27, "bold"),
            fg="red",
            bg="#f0f0f0",
            
        )
        self.change_label.pack(side="left", padx=20)
        
        right_buttons_frame = tk.Frame(self.payment_frame, bg="#f0f0f0")
        right_buttons_frame.pack(side="right", expand=True, fill="x", anchor="e")

        # Time Label 
        self.time_label = tk.Label(
            right_buttons_frame,
            font=("Arial", 24, "bold"),
            fg="navy",
            bg="#f0f0f0"
            
        )
        self.time_label.pack(side="right", padx=32)

        # Print Button
        self.print_button = tk.Button(
            right_buttons_frame,  
            text="Printo Faturen",
            font=("Arial", 18),
            bg="blue",
            fg="white",
            command=self.print_receipt
        )
        self.print_button.pack(side="right", padx=10)
        self.update_clock()  


    def focus_barcode_entry(self, event):
        """Rifokuso në barcode_entry nëse klikimi nuk është në payment_entry."""
        widget = self.root.winfo_containing(event.x_root, event.y_root)
        if not isinstance(widget, tk.Entry):
            self.barcode_entry.focus_set()

    def scan_barcode(self, event):
        input_text = self.barcode_entry.get().strip()
        barcode = None
        
        # Check for exact barcode match
        if input_text in PRODUCTS:
            barcode = input_text
        else:
           
            input_lower = input_text.lower().strip()
            matches = []
            for code, product in PRODUCTS.items():
                product_name_lower = product["name"].lower()
                if input_lower in product_name_lower:
                    matches.append((code, product))
            
            if not matches:
                messagebox.showerror("Gabim", "Produkti nuk u gjet!")
                self.barcode_entry.delete(0, tk.END)
                return
            elif len(matches) == 1:
                barcode = matches[0][0]
            else:
                self.show_product_suggestions(matches)
                return  
        
        # Add to cart if barcode found
        if barcode:
            self.add_product_to_cart(barcode)
            self.barcode_entry.delete(0, tk.END)
        self.barcode_entry.focus_set()

    def add_product_to_cart(self, barcode):
        if barcode in self.cart:
            self.cart[barcode]["quantity"] += 1
        else:
            self.cart[barcode] = {
                "name": PRODUCTS[barcode]["name"],
                "price": PRODUCTS[barcode]["price"],
                "quantity": 1
            }
        self.update_cart()

    def show_product_suggestions(self, matches):
        suggestion_window = tk.Toplevel(self.root)
        suggestion_window.title("Zgjidhni Produktin")
        suggestion_window.geometry("600x400")
        
        listbox = tk.Listbox(suggestion_window, font=("Arial", 18))
        listbox.pack(expand=True, fill="both", padx=10, pady=10)
        
        codes = []
        for code, product in matches:
            display_text = f"{product['name']} - {product['price']}€"
            listbox.insert(tk.END, display_text)
            codes.append(code)
        
        def on_select(event=None):
            selected_index = listbox.curselection()
            if selected_index:
                selected_code = codes[selected_index[0]]
                self.add_product_to_cart(selected_code)
                self.barcode_entry.delete(0, tk.END)
                self.barcode_entry.focus_set()
                suggestion_window.destroy()
        
        listbox.selection_set(0)
        listbox.activate(0)
        listbox.focus_set()
        
        # Bind keyboard events
        listbox.bind("<Double-1>", on_select)
        listbox.bind("<Return>", on_select)  
            
        select_button = tk.Button(
            suggestion_window,
            text="Zgjidh",
            font=("Bold", 18),
            command=on_select
        )
        select_button.pack(pady=10)
        suggestion_window.bind("<Escape>", lambda e: suggestion_window.destroy())


    def update_cart(self):
        for row in self.tree.get_children():
            self.tree.delete(row)
        total_price = 0
        for barcode, item in self.cart.items():
            total_item_price = item["price"] * item["quantity"]
            self.tree.insert("", tk.END, values=(
                barcode,
                item["name"],
                f"{item['price']:.2f}€",
                item["quantity"],
                f"{total_item_price:.2f}€"
            ))
            total_price += total_item_price
        self.total_label.config(text=f"TOTAL: {total_price:.2f}€")

    def on_double_click(self, event):
        region = self.tree.identify("region", event.x, event.y)
        if region == "cell":
            column = self.tree.identify_column(event.x)
            if column == "#4":
                item = self.tree.selection()[0]
                barcode = self.tree.item(item, "values")[0]
                current_quantity = self.cart[barcode]["quantity"]
                new_quantity = simpledialog.askinteger("Ndrysho Sasinë", 
                                                      "Shkruani sasinë e re:", 
                                                      parent=self.root, 
                                                      minvalue=1)
                if new_quantity:
                    self.cart[barcode]["quantity"] = new_quantity
                    self.update_cart()

    def print_receipt(self):
        if not self.cart:
            messagebox.showwarning("Gabim", "Nuk ka produkte në shportë për të printuar!")
            return
        
        receipt = "===== Fatura Fiskale =====\n"
        receipt += f"Data: {datetime.datetime.now().strftime('%d-%m-%Y %H:%M:%S')}\n"  # SHTONI KËTË
        receipt += f"{'Barkodi':<15} {'Emërtimi':<20} {'Sasia':<10} {'Çmimi':<10} {'Totali':<10}\n"
        receipt += "-" * 65 + "\n"
        
        total_price = 0
        for barcode, item in self.cart.items():
            total_item_price = item["price"] * item["quantity"]
            receipt += f"{barcode:<15} {item['name']:<20} {item['quantity']:<10} {item['price']:.2f}€ {total_item_price:.2f}€\n"
            total_price += total_item_price
        
        receipt += "-" * 65 + "\n"
        receipt += f"TOTAL: {total_price:.2f}€\n"
        receipt += "==========================="
        
        print(receipt)
        messagebox.showinfo("Sukses", "Fatura u printua me sukses!")
        
        self.cart.clear()
        self.update_cart()
        self.total_label.config(text="TOTAL: 0.00€")
        self.change_label.config(text="Kusuri: 0.00€")

    def open_payment_dialog(self):
        if not self.cart:
            messagebox.showwarning("Gabim", "Shtoni produkte në shportë para pagesës!")
            return

        payment_window = tk.Toplevel(self.root)
        payment_window.title("Pagesa")
        payment_window.geometry("400x250")
        payment_window.grab_set()

        tk.Label(payment_window, text="SHËNO SHUMËN E PAGUAR", 
                font=("Arial", 16, "bold"), fg="darkgreen").pack(pady=10)
        
        payment_entry = tk.Entry(payment_window, font=("Arial", 20), justify="center")
        payment_entry.pack(pady=10)
        payment_entry.focus_set()
        payment_entry.bind("<Return>", lambda event: self.calculate_change(payment_entry.get(), payment_window))

        tk.Button(
            payment_window,
            text="LLOGARIT KUSURIN",
            font=("Arial", 14, "bold"),
            bg="#2196F3",
            fg="white",
            command=lambda: self.calculate_change(payment_entry.get(), payment_window)
        ).pack(pady=20)

    def calculate_change(self, paid_amount_str, payment_window):
        try:
            paid_amount = float(paid_amount_str)
            total_price = sum(item["price"] * item["quantity"] for item in self.cart.values())
            
            if paid_amount < total_price:
                messagebox.showerror("Gabim", f"Mungon {(total_price - paid_amount):.2f}€!")
                return
            
            payment_window.destroy()
            self.change_label.config(text=f"KUSURI: {paid_amount - total_price:.2f}€")
            
        except ValueError:
            messagebox.showerror("Gabim", "Ju lutem shkruani një shumë valide!")

    def setup_context_menu(self):
        self.context_menu = tk.Menu(self.root, tearoff=0)
        self.context_menu.add_command(label="Rrit Sasinë", command=self.increase_quantity)
        self.context_menu.add_command(label="Fshij", command=self.remove_selected_item)
        self.tree.bind("<Button-3>", self.show_context_menu)

    def increase_quantity(self):
        selected_item = self.tree.selection()
        if selected_item:
            item_values = self.tree.item(selected_item[0], "values")
            barcode = item_values[0]
            if barcode in self.cart:
                self.cart[barcode]["quantity"] += 1
                self.update_cart()

    def show_context_menu(self, event):
        selected_item = self.tree.identify_row(event.y)
        if selected_item:
            self.tree.selection_set(selected_item)
            self.context_menu.post(event.x_root, event.y_root)

    def remove_selected_item(self):
        selected_item = self.tree.selection()
        if selected_item:
            item_values = self.tree.item(selected_item[0], "values")
            barcode = item_values[0]
            if barcode in self.cart:
                confirm = messagebox.askyesno("Konfirmo", "Dëshironi të fshini këtë produkt?")
                if confirm:
                    del self.cart[barcode]
                    self.update_cart()
    def update_clock(self):
     current_time = datetime.datetime.now().strftime("%H:%M:%S")
     self.time_label.config(text=current_time)
     self.root.after(1000, self.update_clock)

if __name__ == "__main__":
    root = tk.Tk()
    app = POSApp(root)
    app.setup_context_menu()
    app.update_clock()  # Shto këtë linjë
    root.mainloop()
