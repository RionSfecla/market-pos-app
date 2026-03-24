import tkinter as tk
from tkinter import ttk, messagebox, simpledialog
from PIL import Image, ImageTk
import os
import datetime
from tkinter import filedialog
import datetime  

PRODUCTS = {
    "3904023680102": {"name": "Pasta PI&KI", "price": 0.90},
    "3907044380488": {"name": "Qaj Hibiskus", "price": 1.60},
    "3900765410311": {"name": "Supe Viqi Bonafide", "price": 0.40},
    "3903107730030": {"name": "Eks Leng Frutash", "price": 0.60},
    "3850104003189": {"name": "Supe Pule Podravka", "price": 0.50},
    "8445291259331": {"name": "Nescafe Classic", "price": 0.20},
    "3838975567108": {"name": "Argeta", "price": 1.10},
    "6111022110012": {"name": "Peshk Sardine", "price": 1.00},
    "8005121000290": {"name": "Makarona Divella", "price": 1.00},
    "3900765410038": {"name": "Biber Besiana", "price": 1.00},
    "3900765410151": {"name": "Vegete", "price": 1.00},
    "3900102810675": {"name": "Toni Crispy Qips", "price": 0.30},
    "3900102810729": {"name": "Toni Crispy Qips", "price": 0.30},
    "3900102810682": {"name": "Toni Crispy Qips", "price": 0.30},
    "3901101540013": {"name": "Toni Crispy Qips", "price": 0.30},
    "3900102810798": {"name": "Toni Crispy Qips", "price": 0.30},
    "3900102810866": {"name": "Toni Crispy Qips", "price": 0.30},
    "3902634650422": {"name": "Vipa Qips", "price": 0.30},
    "3902634650224": {"name": "Vipa Qips", "price": 0.30},
    "3902634650392": {"name": "Vipa Qips", "price": 0.30},
    "3902634650071": {"name": "Vipa Qips", "price": 0.30},
    "3902634650064": {"name": "Vipa Qips", "price": 0.30},
    "3902634650057": {"name": "Vipa Qips", "price": 0.30},
    "3903107730214": {"name": "Eko Frut", "price": 1.20},
    "3903107730238": {"name": "Eko Frut", "price": 1.20},
    "3903515250427": {"name": "Qaj Emona", "price": 4.50},
    "3900360720020": {"name": "Miell Fellini", "price": 3.90},
    "3903107730054": {"name": "Eks Leng Frutash", "price": 0.60},
    "3903107730016": {"name": "Eks Leng Frutash", "price": 0.60},
    "3903107730153": {"name": "Eks Leng Frutash", "price": 0.60},
    "5304000430276": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430283": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430252": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430245": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430221": {"name": "Jafa Leng Frutash", "price": 0.30},
    "5304000430238": {"name": "Jafa Leng Frutash", "price": 0.30},
    "8690536920686": {"name": "Bingo Faks", "price": 4.00},
    "3902581860776": {"name": "Fresh", "price": 1.30},
    "3600551142562": {"name": "Shampon Ipek", "price": 1.90},
    "3600551142548": {"name": "Shampon Ipek", "price": 1.90},
    "3600551142517": {"name": "Shampon Ipek", "price": 1.90},
    "3600551142500": {"name": "Shampon Ipek", "price": 1.90},
    "1220011": {"name": "Pastrues Per Veshe", "price": 1.90},
    "5319990334411": {"name": "Avaks", "price": 1.40},
    "3900357170050": {"name": "Pampers Active", "price": 5.20},
    "3905362430731": {"name": "Fresh Kunder Mykut", "price": 1.70},
    "3903206930263": {"name": "Kirec", "price": 1.00},
    "5319990334053": {"name": "Avaks Per Xhama", "price": 1.30},
    "3800718001422": {"name": "Sfungjer", "price": 0.15},
    "3904233260286": {"name": "Shampon per duar", "price": 1.30},
    "3906692510681": {"name": "Palloma", "price": 1.10},
    "8682009862449": {"name": "Palloma", "price": 1.10},
    "6971667736547": {"name": "Brushe per Dhembe Dcorsco", "price": 1.00},
    "6920247755980": {"name": "Brushe per Dhembe Cobor", "price": 0.50},
    "3908068650199": {"name": "Salveta", "price": 0.80},
    "6922871179897": {"name": "Peceta Higjienike (Olloshka)", "price": 1.00},
    "8681049003058": {"name": "Peceta Higjienike (Olloshka)", "price": 1.00},
    "739835000922": {"name": "Shampon per duar", "price": 1.00},
    "8693495051170": {"name": "Shampon per duar", "price": 1.00},
    "2306021901097": {"name": "Bateria Delex", "price": 0.50},
    "3902782250383": {"name": "Folje Alumini", "price": 1.00},
    "8718951076372": {"name": "Folje Alumini", "price": 1.00},
    "8720181377303": {"name": "Domestos", "price": 1.60},
    "7820791996848": {"name": "Izolir i vogel", "price": 0.00},
    "3902136970165": {"name": "Pire e vogel", "price": 0.70},
    "3907396310034": {"name": "Vaj sofra", "price": 1.50},
    "3903671531293": {"name": "Vaj", "price": 1.50},
    "5319991441163": {"name": "Uthull", "price": 0.80},
    "3900270480021": {"name": "Keqap", "price": 1.00},
    "3905308480059": {"name": "Majonez", "price": 1.50},
    "3909993660239": {"name": "Kupe e madhe Eli", "price": 0.80},
    "3902634650095": {"name": "Vipa Keqap i madh", "price": 1.20},
    "3902634650552": {"name": "Vipa Onion i madh", "price": 1.20},
    "3902634650569": {"name": "Vipa Grill Chips i madh", "price": 1.20},
    "3902634650637": {"name": "Vipa Classic i madh", "price": 1.20},
    "3902634650118": {"name": "Vipa Paprika i madh", "price": 1.20},
    "3902634650101": {"name": "Vipa Chillipepper i madh", "price": 1.20},
    "3905350810743": {"name": "Vipa Kaqik i madh", "price": 1.20},
    "3906139460364": {"name": "Keksa Minex", "price": 1.40},
    "3906139460319": {"name": "Keksa tblum", "price": 1.00},
    "3903870460745": {"name": "Ela Mix", "price": 1.40},
    "3903870460523": {"name": "Romantica", "price": 1.40},
    "8692361014790": {"name": "Lala-mix", "price": 1.40},
    "3900334910389": {"name": "PIKI biscota", "price": 1.40},
    "3903870460981": {"name": "Jumbo", "price": 1.40},
    "3800065711524": {"name": "Classic", "price": 1.40},
    "8600462042536": {"name": "Noblice", "price": 1.40},
    "3800061609832": {"name": "Prestige strawberry", "price": 1.40},
    "3904292630167": {"name": "Motti", "price": 1.40},
    "8600946851081": {"name": "Choco Biscuit", "price": 1.40},
    "5319991400054": {"name": "Kifle", "price": 0.40},
    "8690526033754": {"name": "Pop kek", "price": 0.30},
    "3859892800338": {"name": "Krem Banane", "price": 0.10},
    "3901774400232": {"name": "Fara Djeges", "price": 0.50},
    "3909993660253": {"name": "Fara Djeges", "price": 0.50},
    "3901774400270": {"name": "Fara Kungulli e madhe", "price": 1.50},
    "8693029604926": {"name": "Jelaxy Belts", "price": 0.10},
    "12200123": {"name": "Banane", "price": 0.00},
    "12200124": {"name": "Molla", "price": 0.00},
    "1200125": {"name": "Qepe", "price": 0.00},
    "1200126": {"name": "Uje Bidon", "price": 1.10},
    "1200127": {"name": "Uje Miros Komplet", "price": 2.00},
    "3906139460203": {"name": "Shtapiqa Minex i madh", "price": 0.80},
    "3900720910016": {"name": "Pambuk Sheqer", "price": 0.30},
    "5319990934284": {"name": "Opss Rolls", "price": 1.30},
    "3906139460470": {"name": "Kikirika Minex``", "price": 1.90},
    "3909993660376": {"name": "Kikirika Eli", "price": 1.90},
    "3906139460142": {"name": "Kikirika Minex", "price": 1.90},
    "5449000081254": {"name": "Fanta Tropical", "price": 1.20},
    "3905960670201": {"name": "Uje Miros i vogel", "price": 0.30},
    "3909993660147": {"name": "fare e vogel e zeze", "price": 0.10},
    "3909993660109": {"name": "fare e vogel kungulli", "price": 0.25},
    "3901774400089": {"name": "fare e vogel e bardhe", "price": 0.10},
    "3906139460012": {"name": "shtapiq i vogel", "price": 0.20},
    "3906139460722": {"name": "Nodello Lemon", "price": 1.30},
    "3906139460043": {"name": "Nodello", "price": 1.30},
    "6191594001017": {"name": "Hurme", "price": 1.00},
    "3900102810101": {"name": "Smok me Loje", "price": 0.30},
    "3875000052222": {"name": "Tops", "price": 0.60},
    "3909993660093": {"name": "fare kungulli Eli", "price": 0.50},
    "5319990934796": {"name": "Opss Keqap", "price": 0.30},
    "5319990934383": {"name": "Opss Me Loje", "price": 0.30},
    "5319990934543": {"name": "Opss Kupa", "price": 0.50},
    "5310041000446": {"name": "Zhele", "price": 1.70},
    "5310041000569": {"name": "Llokum", "price": 1.70},
    "3909993660024": {"name": "Miser Per Kupa", "price": 0.50},
    "5310119000897": {"name": "Rollade Swiss Rolls", "price": 1.40},
    "3900372010034": {"name": "Qumesht Vita", "price": 1.30},
    "3838800040578": {"name": "Qumesht Alpsko", "price": 1.50},
    "3902756210306": {"name": "Kakao Pluhur", "price": 0.80},
    "3902136970127": {"name": "Kakao Pluhur", "price": 0.80},
    "3902634650088": {"name": "Vipa Hot Dog Sticks", "price": 0.30},
    "5319990934277": {"name": "Smok me Kikirik", "price": 0.10},
    "3904750980469": {"name": "Prince Kafe Turke", "price": 1.60},
    "3902634650712": {"name": "Vipa Dinos", "price": 0.10},
    "3902634650286": {"name": "Vipa Chicken Sticks", "price": 0.10},
    "3900102810279": {"name": "Toni Pizza Smok", "price": 0.10},
    "3902634650491": {"name": "Vipa Flips Keqap", "price": 0.10},
    "3902634650125": {"name": "Vipa Sticks Keqap", "price": 0.10},
    "3900102810569": {"name": "Toni Dinos Grill", "price": 0.10},
    "3900102810354": {"name": "Toni Snacks Grill", "price": 0.10},
    "3902634650460": {"name": "Vipa Flips Grill", "price": 0.10},
    "3902634650507": {"name": "Vipa Flips Chilli", "price": 0.10},
    "3902634650484": {"name": "Vipa Flips Pizza", "price": 0.10},
    "3900102810552": {"name": "Toni Dinos Keqap", "price": 0.10},
    "3900102810347": {"name": "Toni Snacks Keqap", "price": 0.10},
    "3907044380488": {"name": "Qaj Hibiskus", "price": 1.60},
    "8600101990259": {"name": "Jaffa Apricot", "price": 0.30},
    "8600101990143": {"name": "Jaffa Ananas", "price": 0.30},
    "8005121000085": {"name": "Shpageta Divella", "price": 1.00},
    "3900357170012": {"name": "Oriz Ducato di Mantova", "price": 1.50},
    "8008857300603": {"name": "Pasta Reggia", "price": 1.00},
    "8005121000535": {"name": "Makarona Divella", "price": 1.00},
    "5304000416355": {"name": "Sheqer 1kg", "price": 1.30},
    "3903976460106": {"name": "Sheqer 5kg", "price": 4.50},
    "3870009000014": {"name": "Kryp", "price": 0.60},
    "3901009470276": {"name": "Pasul Essi", "price": 2.40},
    "3907773710198": {"name": "Qese Per Friz", "price": 0.30},
    "3902756210399": {"name": "Evko Konzervans", "price": 0.15},
    "3902136970530": {"name": "Sode Bikarbonati", "price": 0.15},
    "3900765410076": {"name": "Piper i zi", "price": 0.15},
    "3900024320092": {"name": "Kokos", "price": 0.60},
    "3902136970448": {"name": "Rrush i terur", "price": 0.80},
    "5310206006863": {"name": "Cokollate per Torte", "price": 0.60},
    "5319990256720": {"name": "Cokollate per torte", "price": 0.60},
    "5310005001151": {"name": "Puding Cokollate", "price": 0.40},
    "3902136970028": {"name": "Puding Vanilla", "price": 0.40},
    "8004172000907": {"name": "Halta", "price": 2.80},
    "8004172000365": {"name": "Sania", "price": 2.70},
    "3909993660017": {"name": "Eli Krem Karramel", "price": 1.80},
    "4014500040219": {"name": "Shmand", "price": 0.85},
    "8004172000303": {"name": "Halta Per Torte", "price": 1.80},
    "3902223530517": {"name": "Jogurt Drena", "price": 1.20},
    "3900864520997": {"name": "Sallama Koral", "price": 0.70},
    "3902076611227": {"name": "red rain i vogel", "price": 0.30},
    "3905826510054": {"name": "Fluidi Orange i vogel", "price": 0.30},
    "3902076610022": {"name": "Rc Cola e vogel", "price": 0.40},
    "3900386780046": {"name": "Uje i vogel Dea", "price": 0.30},
    "3905960670713": {"name": "Uje i tharbet Miros", "price": 0.30},
    "3859889940849": {"name": "Di-go kvasac per buke", "price": 2.00},
    "3905826510047": {"name": "Fluidi biter lemon i vogel", "price": 0.30},
    "3902076610893": {"name": "Double Force e vogel", "price": 0.50},
    "3902076611647": {"name": "Jaffa Lemonade  e vogel", "price": 0.70},
    "3902076611111": {"name": "Jaffa Apple e vogel", "price": 0.40},
    "5449000042101": {"name": "Fanta Lemenke Tropical", "price": 0.70},
    "5449000214911": {"name": "Coca Cola Lemenke", "price": 0.70},
    "3900518300012": {"name": "Golden Eagle Lemenke", "price": 0.50},
    "5449000214805": {"name": "Fanta Orange Lemenke", "price": 0.70},
    "3902076610015": {"name": "Rc Cola", "price": 1.10},
    "3902076610343": {"name": "Jaffa Orange Nectarina", "price": 1.20},
    "5449000000286": {"name": "Coca Cola 2l", "price": 1.60},
    "3902076611609": {"name": "Jaffa Red Apple", "price": 1.20},
    "3902076610336": {"name": "Jaffa Orange", "price": 1.20},
    "3900386780008": {"name": "Uje Dea", "price": 0.40},
    "3905826850112": {"name": "Rc Orange", "price": 1.10},
    "3902076610862": {"name": "Red Rain", "price": 1.20},
    "5449000133724": {"name": "Coca Cola Zero 1l", "price": 1.20},
    "3902076610909": {"name": "Double Force", "price": 1.20},
    "12200128": {"name": "Suxhuk", "price": 2.80},
    "": {"name": "Mish i bardhe", "price": 5.00},
    "12200129": {"name": "Kaqika", "price": 2.30},
    "": {"name": "Mushkri", "price": 1.50},
    "": {"name": "Pete per Pite", "price": 1.00},
    "": {"name": "Multi Sola", "price": 1.40},
    "": {"name": "Ice tea Sole", "price": 1.30},
    "12200135": {"name": "Veze komplet", "price": 3.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
    "": {"name": "", "price": 0.00},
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
        # Right Buttons Frame (SHTONI KËTË)
        right_buttons_frame = tk.Frame(self.payment_frame, bg="#f0f0f0")
        right_buttons_frame.pack(side="right", expand=True, fill="x", anchor="e")

        # Time Label (SHTONI KËTË)
        self.time_label = tk.Label(
            right_buttons_frame,
            font=("Arial", 24, "bold"),
            fg="navy",
            bg="#f0f0f0"
            
        )
        self.time_label.pack(side="right", padx=32)

        # Print Button
        self.print_button = tk.Button(
            right_buttons_frame,  # Ndrysho parent në right_buttons_frame
            text="Printo Faturen",
            font=("Arial", 18),
            bg="blue",
            fg="white",
            command=self.print_receipt
        )
        self.print_button.pack(side="right", padx=10)
        self.update_clock()  # SHTONI KËTË RRESHT KËTU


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
            # Search for products containing the input text in name (case-insensitive)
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
                return  # Do not clear entry yet
        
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
        listbox.bind("<Return>", on_select)  # Enter key binding
            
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