"""
Work Schedule Generator — pure Python stdlib, no third-party modules.
Uses ttk.Style with theme "default" so macOS honours button colours.
"""

import tkinter as tk
from tkinter import ttk, messagebox, filedialog
import datetime, calendar, zipfile, os

# ── Quarter / Phase ────────────────────────────────────────────────────────────
PHASE_MAP   = {1: "Planning", 2: "Execution", 3: "After Action"}
QUARTER_MAP = {1:(1,2,3), 2:(4,5,6), 3:(7,8,9), 4:(10,11,12)}

def get_phase(month):
    for q, months in QUARTER_MAP.items():
        if month in months:
            return PHASE_MAP[months.index(month)+1], q
    return "Unknown", 0

# ── XLSM builder ───────────────────────────────────────────────────────────────

def col_letter(n):
    r = ""
    while n:
        n, rem = divmod(n-1, 26)
        r = chr(65+rem) + r
    return r

def cell_ref(row, col): return f"{col_letter(col)}{row}"

def xe(s):
    if not isinstance(s, str): s = str(s) if s is not None else ""
    return s.replace("&","&amp;").replace("<","&lt;").replace(">","&gt;").replace('"',"&quot;").replace("'","&apos;")

S_GH=1; S_NT=2; S_GB=3; S_DA=4

STYLES_XML = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<styleSheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main">
  <fonts count="4">
    <font><sz val="10"/><name val="Arial"/></font>
    <font><sz val="11"/><b/><name val="Arial"/></font>
    <font><sz val="13"/><b/><name val="Arial"/><color rgb="FFFFFFFF"/></font>
    <font><sz val="10"/><b/><name val="Arial"/><color rgb="FFFFFFFF"/></font>
  </fonts>
  <fills count="5">
    <fill><patternFill patternType="none"/></fill>
    <fill><patternFill patternType="gray125"/></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FFC6EFCE"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF1F4E79"/></patternFill></fill>
    <fill><patternFill patternType="solid"><fgColor rgb="FF808080"/></patternFill></fill>
  </fills>
  <borders count="2">
    <border><left/><right/><top/><bottom/><diagonal/></border>
    <border>
      <left style="thin"><color rgb="FF000000"/></left>
      <right style="thin"><color rgb="FF000000"/></right>
      <top style="thin"><color rgb="FF000000"/></top>
      <bottom style="thin"><color rgb="FF000000"/></bottom>
    </border>
  </borders>
  <cellStyleXfs count="1"><xf numFmtId="0" fontId="0" fillId="0" borderId="0"/></cellStyleXfs>
  <cellXfs count="5">
    <xf numFmtId="0" fontId="0" fillId="0" borderId="0" xfId="0"/>
    <xf numFmtId="0" fontId="1" fillId="2" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="2" fillId="3" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="3" fillId="4" borderId="1" xfId="0" applyFont="1" applyFill="1" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
    <xf numFmtId="0" fontId="0" fillId="0" borderId="1" xfId="0" applyBorder="1" applyAlignment="1"><alignment horizontal="center" vertical="center" wrapText="1"/></xf>
  </cellXfs>
</styleSheet>'''

def build_sheet_xml(title, days):
    rows=[]; merges=[]; r=1
    def c(row,col,val,s):
        return f'<c r="{cell_ref(row,col)}" s="{s}" t="inlineStr"><is><t>{xe(val)}</t></is></c>'
    merges.append(f"A1:{col_letter(5)}1")
    cells = c(r,1,title,S_NT)+"".join(c(r,i,"",S_NT) for i in range(2,6))
    rows.append(f'<row r="{r}" ht="24" customHeight="1">{cells}</row>')
    r+=2
    for day in days:
        ds = fmt_date(day["date"], "%-d-%b")
        dn = day["date"].strftime("%A").upper()
        cells = c(r,1,ds,S_GH)+c(r,2,dn,S_GH)+c(r,3,"LOCATION",S_GH)+c(r,4,"POC",S_GH)+c(r,5,"ATTENDEES",S_GH)
        rows.append(f'<row r="{r}" ht="18" customHeight="1">{cells}</row>')
        r+=1
        for ev in day["events"]:
            if ev.get("banner"):
                merges.append(f"B{r}:{col_letter(5)}{r}")
                cells = c(r,1,ev.get("time",""),S_GB)+c(r,2,ev.get("label",""),S_GB)+"".join(c(r,i,"",S_GB) for i in range(3,6))
            else:
                cells = c(r,1,ev.get("time",""),S_DA)+c(r,2,ev.get("event",""),S_DA)+c(r,3,ev.get("location",""),S_DA)+c(r,4,ev.get("poc",""),S_DA)+c(r,5,ev.get("attendees",""),S_DA)
            rows.append(f'<row r="{r}" ht="18" customHeight="1">{cells}</row>')
            r+=1
        r+=1
    mg = f'<mergeCells count="{len(merges)}">{"".join(f"<mergeCell ref={chr(34)}{m}{chr(34)}/>" for m in merges)}</mergeCells>' if merges else ""
    cols = '<col min="1" max="1" width="12" customWidth="1"/><col min="2" max="2" width="32" customWidth="1"/><col min="3" max="3" width="22" customWidth="1"/><col min="4" max="4" width="22" customWidth="1"/><col min="5" max="5" width="20" customWidth="1"/>'
    return f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<worksheet xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  <sheetViews><sheetView workbookViewId="0"/></sheetViews>
  <sheetFormatPr defaultRowHeight="15"/>
  <cols>{cols}</cols>
  <sheetData>{"".join(rows)}</sheetData>
  {mg}
</worksheet>'''

def build_xlsm(path, meta, days):
    month=meta["month"]; year=meta["year"]
    phase,q=get_phase(month); mn=datetime.date(year,month,1).strftime("%B")
    title=f"Q{q} - {phase} Schedule  |  {mn} {year}"
    sn=f"{mn} {year}"
    CT=f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Override PartName="/xl/workbook.xml" ContentType="application/vnd.ms-excel.sheet.macroEnabled.main+xml"/>
  <Override PartName="/xl/worksheets/sheet1.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.worksheet+xml"/>
  <Override PartName="/xl/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.styles+xml"/>
  <Override PartName="/xl/sharedStrings.xml" ContentType="application/vnd.openxmlformats-officedocument.spreadsheetml.sharedStrings+xml"/>
</Types>'''
    RR='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="xl/workbook.xml"/></Relationships>'
    WB=f'<?xml version="1.0" encoding="UTF-8" standalone="yes"?><workbook xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"><sheets><sheet name="{xe(sn)}" sheetId="1" r:id="rId1"/></sheets></workbook>'
    XR='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships"><Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/worksheet" Target="worksheets/sheet1.xml"/><Relationship Id="rId2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/><Relationship Id="rId3" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/sharedStrings" Target="sharedStrings.xml"/></Relationships>'
    SS='<?xml version="1.0" encoding="UTF-8" standalone="yes"?><sst xmlns="http://schemas.openxmlformats.org/spreadsheetml/2006/main" count="0" uniqueCount="0"/>'
    with zipfile.ZipFile(path,"w",zipfile.ZIP_DEFLATED) as zf:
        zf.writestr("[Content_Types].xml",CT); zf.writestr("_rels/.rels",RR)
        zf.writestr("xl/workbook.xml",WB); zf.writestr("xl/_rels/workbook.xml.rels",XR)
        zf.writestr("xl/worksheets/sheet1.xml",build_sheet_xml(title,days))
        zf.writestr("xl/styles.xml",STYLES_XML); zf.writestr("xl/sharedStrings.xml",SS)


# ── Event templates (common recurring events by phase + day) ──────────────────
EVENT_TEMPLATES = {
    "Planning - Saturday": [
        {"time": "0630-0700", "event": "Leadership Meeting",          "location": "Borden",               "poc": "CC",            "attendees": "Leadership", "banner": False},
        {"time": "0700-0715", "event": "Accountability",              "location": "Borden",               "poc": "Flight Chiefs", "attendees": "ALL",        "banner": False},
        {"time": "0715-0800", "event": "All Call",                    "location": "Borden",               "poc": "CC",            "attendees": "ALL",        "banner": False},
        {"time": "0830-1100", "event": "Admin Actions / CBTs / EPBs", "location": "ARSOC",               "poc": "Flight Chiefs", "attendees": "ALL",        "banner": False},
        {"time": "1300-1500", "event": "Resource Planning",           "location": "ARSOC",               "poc": "CPT Martinez",  "attendees": "ALL",        "banner": False},
    ],
    "Planning - Sunday": [
        {"time": "0700-0900", "event": "Squadron PT",                 "location": "Kelly Fitness Center", "poc": "SMSgt Honie",   "attendees": "ALL", "banner": False},
        {"time": "0900-1100", "event": "Admin Actions / CBTs / EPBs", "location": "ARSOC",               "poc": "Flight Chiefs", "attendees": "ALL", "banner": False},
        {"time": "1200-1500", "event": "Exercise Planning",           "location": "ARSOC",               "poc": "CPT Martinez",  "attendees": "ALL", "banner": False},
        {"time": "1515-1600", "event": "All Call",                    "location": "Borden",              "poc": "CC",            "attendees": "ALL", "banner": False},
    ],
    "Execution - Saturday": [
        {"time": "0700-0900", "event": "Squadron PT",                 "location": "Kelly Fitness Center", "poc": "SMSgt Honie",  "attendees": "ALL",        "banner": False},
        {"time": "0900-1100", "event": "Admin Actions / CBTs / EPBs", "location": "ARSOC",               "poc": "Flight Chiefs",  "attendees": "ALL",        "banner": False},
        {"time": "1200-1500", "event": "Exercise AAR",                "location": "ARSOC",               "poc": "CPT Martinez",  "attendees": "ALL",        "banner": False},
    ],
    "After Action - Saturday": [
        {"time": "0630-0700", "event": "Leadership Meeting",          "location": "Borden",               "poc": "CC",            "attendees": "Leadership", "banner": False},
        {"time": "0700-0715", "event": "Accountability",              "location": "Borden",               "poc": "Flight Chiefs", "attendees": "ALL",        "banner": False},
        {"time": "0715-0800", "event": "All Call",                    "location": "Borden",               "poc": "CC",            "attendees": "ALL",        "banner": False},
        {"time": "0830-1100", "event": "Admin Actions / CBTs / EPBs", "location": "ARSOC",               "poc": "Flight Chiefs", "attendees": "ALL",        "banner": False},
    ],
}

def get_template_key(phase, weekday_name):
    """Return a template key like 'Planning - Saturday' if one exists."""
    key = f"{phase} - {weekday_name}"
    return key if key in EVENT_TEMPLATES else None

# ── GUI ────────────────────────────────────────────────────────────────────────

def fmt_date(d, fmt):
    """Cross-platform date formatting — handles %-d (Linux/Mac) on Windows too."""
    import platform
    if platform.system() == "Windows":
        fmt = fmt.replace("%-d", "%#d")
    return d.strftime(fmt)



BG = "#d9d9d9"

# ══════════════════════════════════════════════════════════════════════════════
#  DRILL DATES — Add new years here as needed
#
#  Format:
#    YEAR: {
#        MONTH_NUMBER: ["YYYY-MM-DD", "YYYY-MM-DD", ...],
#    }
#
#  To add 2027 dates, copy the 2026 block below, change the year to 2027,
#  and update the dates. The app will automatically use whichever year
#  is selected in the Year field.
# ══════════════════════════════════════════════════════════════════════════════

DRILL_DATES = {
    2026: {
        7:  ["2026-07-25", "2026-07-26"],
        8:  ["2026-08-08", "2026-08-09"],
        9:  ["2026-09-12", "2026-09-13"],
        10: ["2026-10-03", "2026-10-04"],
        11: ["2026-11-05", "2026-11-06", "2026-11-07", "2026-11-08"],
    },
    # ── Add 2027 dates below when available ───────────────────────────────────
    # 2027: {
    #     1:  ["2027-01-XX", "2027-01-XX"],
    #     2:  ["2027-02-XX", "2027-02-XX"],
    #     3:  ["2027-03-XX", "2027-03-XX"],
    #     4:  ["2027-04-XX", "2027-04-XX"],
    #     5:  ["2027-05-XX", "2027-05-XX"],
    #     6:  ["2027-06-XX", "2027-06-XX"],
    #     7:  ["2027-07-XX", "2027-07-XX"],
    #     8:  ["2027-08-XX", "2027-08-XX"],
    #     9:  ["2027-09-XX", "2027-09-XX"],
    #     10: ["2027-10-XX", "2027-10-XX"],
    #     11: ["2027-11-XX", "2027-11-XX"],
    #     12: ["2027-12-XX", "2027-12-XX"],
    # },
}

def apply_style():
    """Use ttk default theme — the only theme that honours bg/fg on macOS."""
    s = ttk.Style()
    s.theme_use("default")
    s.configure("G.TButton",
                font=("Arial", 12, "bold"),
                foreground="white",
                background="#666666",
                bordercolor="#333333",
                focuscolor="#666666",
                relief="raised",
                padding=(12, 7))
    s.map("G.TButton",
          background=[("active","#888888"),("pressed","#444444")],
          foreground=[("active","white"),("pressed","white")])
    s.configure("TCombobox", font=("Arial", 11))

def btn(parent, text, cmd, width=None):
    kw = {"style":"G.TButton","text":text,"command":cmd}
    if width: kw["width"]=width
    return ttk.Button(parent, **kw)

def lbl(parent, text, bold=False, size=11, fg="#000000"):
    return tk.Label(parent, text=text, bg=BG,
                    fg=fg, font=("Arial",size,"bold" if bold else "normal"))

def hdr(parent, text):
    f = tk.Frame(parent, bg="#444444", pady=1)
    tk.Label(f, text=text, bg="#444444", fg="white",
             font=("Arial",11,"bold"), padx=10, pady=5).pack(side="left")
    return f



# ── Splash screen ─────────────────────────────────────────────────────────────

class SplashScreen(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("")
        self.configure(bg="#1a1a2e")
        self.resizable(False, False)
        # Remove title bar for a clean splash look
        self.overrideredirect(True)

        # Center the window on screen
        w, h = 480, 520
        sw = self.winfo_screenwidth()
        sh = self.winfo_screenheight()
        x = (sw - w) // 2
        y = (sh - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")

        self._alpha = 0.0
        self._launching = False
        self.attributes("-alpha", self._alpha)
        self._build()
        self._fade_in()

    def _build(self):
        # Outer frame fills the entire window
        outer = tk.Frame(self, bg="#1a1a2e")
        outer.place(relx=0, rely=0, relwidth=1, relheight=1)

        # Inner frame centered both horizontally and vertically
        inner = tk.Frame(outer, bg="#1a1a2e")
        inner.place(relx=0.5, rely=0.5, anchor="center")

        tk.Label(inner, text="273D CYBERSPACE OPS SQ",
                 bg="#1a1a2e", fg="#c8a96e",
                 font=("Arial", 16, "bold")).pack(pady=20)
        tk.Label(inner, text="OCCULTA VERITAS REVELIS",
                 bg="#1a1a2e", fg="#8a7a5a",
                 font=("Arial", 11, "italic")).pack(pady=10)
        tk.Label(inner, text="Click to open Schedule Generator",
                 bg="#1a1a2e", fg="#666688",
                 font=("Arial", 10)).pack(pady=20)

        # Bind click on every layer so anywhere works
        for widget in [self, outer, inner]:
            widget.bind('<Button-1>', lambda e: self._launch())

        # Subtle border ring around window
        self.configure(highlightbackground="#c8a96e",
                       highlightthickness=2)

    def _fade_in(self, step=0):
        try:
            self._alpha = min(1.0, step * 0.05)
            self.attributes("-alpha", self._alpha)
            if self._alpha < 1.0:
                self.after(30, self._fade_in, step + 1)
        except tk.TclError:
            pass

    def _launch(self):
        """Fade out, then open the main app."""
        if not self._launching:
            self._launching = True
            self._fade_out()

    def _fade_out(self, step=20):
        try:
            alpha = step * 0.05
            self.attributes("-alpha", alpha)
            if alpha > 0:
                self.after(25, self._fade_out, step - 1)
            else:
                self.destroy()
                app = ScheduleApp()
                app.attributes("-alpha", 0.0)
                app.update()
                self._fade_main_in(app, 0)
        except tk.TclError:
            pass

    def _fade_main_in(self, app, step):
        try:
            alpha = min(1.0, step * 0.05)
            app.attributes("-alpha", alpha)
            if alpha < 1.0:
                app.after(30, self._fade_main_in, app, step + 1)
        except tk.TclError:
            pass

# ── Main window ────────────────────────────────────────────────────────────────

class ScheduleApp(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Work Schedule Generator")
        self.configure(bg=BG)
        self.resizable(True, True)
        apply_style()
        self.days_data = []
        self._build_ui()
        self.geometry("960x580")

    def _build_ui(self):
        hdr(self, "  Schedule Info").pack(fill="x")

        row = tk.Frame(self, bg=BG, padx=14, pady=10)
        row.pack(fill="x")

        lbl(row,"Year:").grid(row=0,column=0,sticky="e",padx=4)
        self.year_var = tk.StringVar(value=str(datetime.date.today().year))
        tk.Entry(row, textvariable=self.year_var, width=7,
                 font=("Arial",11)).grid(row=0,column=1,sticky="w",padx=8)

        lbl(row,"Month:").grid(row=0,column=2,sticky="e",padx=4)
        self.month_var = tk.StringVar()
        months=[datetime.date(2000,m,1).strftime("%B") for m in range(1,13)]
        cb=ttk.Combobox(row,textvariable=self.month_var,values=months,
                        width=13,state="readonly",font=("Arial",11))
        cb.grid(row=0,column=3,sticky="w",padx=8)
        cb.current(datetime.date.today().month-1)
        cb.bind("<<ComboboxSelected>>",lambda e:(self._refresh_phase(), self._auto_load_drill_dates()))

        lbl(row,"Phase:").grid(row=0,column=4,sticky="e",padx=4)
        self.phase_lbl = tk.Label(row,text="",bg=BG,
                                  font=("Arial",11,"bold"),fg="#003366",width=20)
        self.phase_lbl.grid(row=0,column=5,sticky="w")
        self._refresh_phase()

        hdr(self,"  Days in Schedule").pack(fill="x",pady=8)

        tf = tk.Frame(self, bg=BG)
        tf.pack(fill="both",expand=True,padx=14,pady=6)
        cols=("Date","Day","Events")
        self.tree=ttk.Treeview(tf,columns=cols,show="headings",
                               selectmode="browse",height=8)
        self.tree.heading("Date",text="Date")
        self.tree.heading("Day",text="Day of Week")
        self.tree.heading("Events",text="Events  (summary)")
        self.tree.column("Date",width=90,anchor="center")
        self.tree.column("Day",width=110,anchor="center")
        self.tree.column("Events",width=620,anchor="w")
        self.tree.pack(side="left",fill="both",expand=True)
        sb=ttk.Scrollbar(tf,orient="vertical",command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        sb.pack(side="right",fill="y")
        self.tree.bind("<Double-1>", lambda e: self._edit_day())

        bf = tk.Frame(self, bg=BG, padx=14, pady=6)
        bf.pack(fill="x")
        btn(bf,"Load Drill Dates",self._load_drill_dates,width=16).pack(side="left",padx=4)
        btn(bf,"Add Day",        self._add_day_dialog,  width=12).pack(side="left",padx=4)
        btn(bf,"Edit Day",       self._edit_day,         width=12).pack(side="left",padx=4)
        btn(bf,"Remove Day",     self._remove_day,       width=12).pack(side="left",padx=4)

        gf = tk.Frame(self, bg=BG, padx=14, pady=8)
        gf.pack(fill="x")
        btn(gf,"Generate Schedule  (.xlsm)",self._generate).pack(fill="x")

    def _refresh_phase(self):
        try:
            m=list(calendar.month_name).index(self.month_var.get())
            p,q=get_phase(m)
            self.phase_lbl.config(text=f"Q{q}  —  {p}")
        except: self.phase_lbl.config(text="")


    def _auto_load_drill_dates(self):
        """Called when month dropdown changes — clears existing days first."""
        try:
            year  = int(self.year_var.get())
            month = list(calendar.month_name).index(self.month_var.get())
        except:
            return
        dates = DRILL_DATES.get(year, {}).get(month, [])
        # Clear all existing days and load the new month's drill dates
        self.days_data = []
        for ds in dates:
            d = datetime.datetime.strptime(ds, "%Y-%m-%d").date()
            self.days_data.append({"date": d, "events": []})
        self.days_data.sort(key=lambda x: x["date"])
        self._refresh_tree()

    def _load_drill_dates(self):
        try:
            year  = int(self.year_var.get())
            month = list(calendar.month_name).index(self.month_var.get())
        except:
            return
        dates = DRILL_DATES.get(year, {}).get(month, [])
        if not dates:
            messagebox.showinfo("No Dates",
                f"No pre-set drill dates found for {self.month_var.get()} {year}.\n"
                "You can still add days manually.")
            return
        added = 0
        for ds in dates:
            d = datetime.datetime.strptime(ds, "%Y-%m-%d").date()
            if not any(x["date"] == d for x in self.days_data):
                self.days_data.append({"date": d, "events": []})
                added += 1
        self.days_data.sort(key=lambda x: x["date"])
        self._refresh_tree()
        if added:
            messagebox.showinfo("Loaded",
                f"Added {added} drill day(s) for {self.month_var.get()} {year}.\n"
                "Select each day and click Edit Day to add events.")

    def _refresh_tree(self):
        self.tree.delete(*self.tree.get_children())
        for d in self.days_data:
            summary=";  ".join(e.get("label",e.get("event","")) for e in d["events"])
            self.tree.insert("","end",values=(
                fmt_date(d["date"], "%-d-%b"),d["date"].strftime("%A"),summary[:100]))

    def _add_day_dialog(self,existing=None,index=None):
        # Default date: first drill date of selected month, else today
        default = datetime.date.today()
        if not existing:
            try:
                year  = int(self.year_var.get())
                month = list(calendar.month_name).index(self.month_var.get())
                dates = DRILL_DATES.get(year,{}).get(month,[])
                if dates:
                    default = datetime.datetime.strptime(dates[0],"%Y-%m-%d").date()
            except:
                pass
        # Determine current phase for template suggestions
        try:
            month  = list(calendar.month_name).index(self.month_var.get())
            phase, _ = get_phase(month)
        except:
            phase = None
        DayDialog(self,on_save=lambda d:self._save_day(d,index),
                  existing=existing,default_date=default,phase=phase)

    def _edit_day(self):
        sel=self.tree.selection()
        if not sel: messagebox.showinfo("Select","Select a day first."); return
        i=self.tree.index(sel[0])
        self._add_day_dialog(existing=self.days_data[i],index=i)

    def _remove_day(self):
        sel=self.tree.selection()
        if not sel: messagebox.showinfo("Select","Select a day first."); return
        i=self.tree.index(sel[0])
        d=self.days_data[i]
        if messagebox.askyesno("Remove",f"Remove {fmt_date(d['date'], '%A, %-d %B')}?"):
            del self.days_data[i]; self._refresh_tree()

    def _save_day(self,dd,index=None):
        if index is None: self.days_data.append(dd)
        else: self.days_data[index]=dd
        self.days_data.sort(key=lambda x:x["date"])
        self._refresh_tree()

    def _generate(self):
        if not self.days_data:
            messagebox.showwarning("Empty","Add at least one day first."); return
        try:
            year=int(self.year_var.get())
            month=list(calendar.month_name).index(self.month_var.get())
        except: messagebox.showerror("Error","Invalid year or month."); return
        mn=datetime.date(year,month,1).strftime("%B")
        out=filedialog.asksaveasfilename(
            defaultextension=".xlsm",
            filetypes=[("Excel Macro-Enabled Workbook","*.xlsm")],
            initialfile=f"Schedule_{mn}_{year}.xlsm")
        if not out: return
        try:
            build_xlsm(out,{"month":month,"year":year},self.days_data)
            messagebox.showinfo("Saved",f"Schedule saved to:\n{out}")
        except Exception as ex:
            messagebox.showerror("Error",str(ex))

# ── Day dialog ─────────────────────────────────────────────────────────────────

class DayDialog(tk.Toplevel):
    def __init__(self,parent,on_save,existing=None,default_date=None,phase=None):
        super().__init__(parent)
        self.on_save=on_save; self.events=[]
        self.title("Add / Edit Day")
        self.configure(bg=BG)
        self.grab_set(); self.resizable(True,True)
        self._default_date=default_date or datetime.date.today()
        self._phase=phase
        self._build()
        self.bind("<Return>", lambda e: self._save())
        if existing:
            self.date_var.set(existing["date"].strftime("%Y-%m-%d"))
            self.events=list(existing["events"]); self._refresh()
        self.geometry("880x560")

    def _build(self):
        top=tk.Frame(self,bg=BG,padx=12,pady=10); top.pack(fill="x")
        lbl(top,"Date  (YYYY-MM-DD):").pack(side="left")
        self.date_var=tk.StringVar(value=self._default_date.strftime("%Y-%m-%d"))
        tk.Entry(top,textvariable=self.date_var,width=14,
                 font=("Arial",11)).pack(side="left",padx=8)

        # Template load button row
        tf2=tk.Frame(self,bg=BG,padx=12,pady=4); tf2.pack(fill="x")
        btn(tf2,"Load Schedule Template",self._load_template,width=22).pack(side="left",padx=4)
        self.tmpl_lbl=tk.Label(tf2,text="",bg=BG,font=("Arial",10),fg="#555555")
        self.tmpl_lbl.pack(side="left",padx=8)
        self._update_template_hint()

        hdr(self,"  Events for this Day").pack(fill="x")
        tf=tk.Frame(self,bg=BG); tf.pack(fill="both",expand=True,padx=12,pady=6)
        cols=("Time","Event / Label","Location","POC","Attendees","Banner?")
        self.et=ttk.Treeview(tf,columns=cols,show="headings",
                              selectmode="browse",height=9)
        for c,w in zip(cols,[110,250,120,140,110,70]):
            self.et.heading(c,text=c); self.et.column(c,width=w,anchor="center")
        self.et.pack(side="left",fill="both",expand=True)
        sb=ttk.Scrollbar(tf,orient="vertical",command=self.et.yview)
        self.et.configure(yscrollcommand=sb.set); sb.pack(side="right",fill="y")
        self.et.bind("<Double-1>", lambda e: self._edit_ev())

        bf=tk.Frame(self,bg=BG,padx=12,pady=6); bf.pack(fill="x")
        btn(bf,"Add Event",   self._add_ev,    width=12).pack(side="left",padx=4)
        btn(bf,"Edit Event",  self._edit_ev,   width=12).pack(side="left",padx=4)
        btn(bf,"Move Up",     self._move_up,   width=10).pack(side="left",padx=4)
        btn(bf,"Move Down",   self._move_down, width=10).pack(side="left",padx=4)
        btn(bf,"Remove Event",self._remove_ev, width=14).pack(side="left",padx=4)

        sf=tk.Frame(self,bg=BG,padx=12,pady=8); sf.pack(fill="x")
        btn(sf,"Save Day",self._save).pack(fill="x")

    def _update_template_hint(self):
        try:
            d = datetime.datetime.strptime(self.date_var.get().strip(),"%Y-%m-%d").date()
            weekday = d.strftime("%A")
            phase   = self._phase or ""
            key = get_template_key(phase, weekday)
            if key:
                self.tmpl_lbl.config(text=f"Template available: {key}",fg="#1a5276")
            else:
                self.tmpl_lbl.config(text=f"No template for {phase} - {weekday}",fg="#888888")
        except:
            self.tmpl_lbl.config(text="Enter a valid date first",fg="#888888")

    def _load_template(self):
        try:
            d = datetime.datetime.strptime(self.date_var.get().strip(),"%Y-%m-%d").date()
            weekday = d.strftime("%A")
        except:
            messagebox.showerror("Bad Date","Enter a valid date first (YYYY-MM-DD)",parent=self)
            return
        phase = self._phase or ""
        key   = get_template_key(phase, weekday)
        if not key:
            # Show all available templates to pick from
            available = list(EVENT_TEMPLATES.keys())
            if not available:
                messagebox.showinfo("No Templates","No event templates are defined yet.",parent=self)
                return
            PickTemplateDialog(self, available, on_pick=self._apply_template)
            return
        if self.events:
            if not messagebox.askyesno("Replace Events",
                    f"This will add the '{key}' template events to this day.\n"
                    "Existing events will be kept. Continue?", parent=self):
                return
        self._apply_template(key)

    def _apply_template(self, key):
        import copy
        for ev in EVENT_TEMPLATES.get(key,[]):
            self.events.append(copy.deepcopy(ev))
        self._refresh()
        messagebox.showinfo("Template Loaded",
            f"Loaded {len(EVENT_TEMPLATES[key])} events from '{key}'.\n"
            "Select 'Resource Planning' and click Edit Event to update the POC/time.",
            parent=self)

    def _refresh(self):
        self.et.delete(*self.et.get_children())
        for e in self.events:
            self.et.insert("","end",values=(
                e.get("time",""),e.get("label",e.get("event","")),
                e.get("location",""),e.get("poc",""),e.get("attendees",""),
                "YES" if e.get("banner") else ""))

    def _add_ev(self,existing=None,index=None):
        EventDialog(self,on_save=lambda ev:self._save_ev(ev,index),existing=existing)

    def _edit_ev(self):
        sel=self.et.selection()
        if not sel: messagebox.showinfo("Select","Select an event first.",parent=self); return
        self._add_ev(existing=self.events[self.et.index(sel[0])],
                     index=self.et.index(sel[0]))

    def _remove_ev(self):
        sel=self.et.selection()
        if not sel: return
        del self.events[self.et.index(sel[0])]; self._refresh()

    def _move_up(self):
        sel=self.et.selection()
        if not sel: return
        i=self.et.index(sel[0])
        if i>0: self.events[i],self.events[i-1]=self.events[i-1],self.events[i]; self._refresh()

    def _move_down(self):
        sel=self.et.selection()
        if not sel: return
        i=self.et.index(sel[0])
        if i<len(self.events)-1: self.events[i],self.events[i+1]=self.events[i+1],self.events[i]; self._refresh()

    def _save_ev(self,ev,index=None):
        if index is None: self.events.append(ev)
        else: self.events[index]=ev
        self._refresh()

    def _save(self):
        try:
            d=datetime.datetime.strptime(self.date_var.get().strip(),"%Y-%m-%d").date()
        except ValueError:
            messagebox.showerror("Bad Date","Use YYYY-MM-DD format, e.g. 2025-06-14",parent=self); return
        self.on_save({"date":d,"events":self.events}); self.destroy()


# ── Template picker dialog ─────────────────────────────────────────────────────

class PickTemplateDialog(tk.Toplevel):
    def __init__(self, parent, options, on_pick):
        super().__init__(parent)
        self.on_pick = on_pick
        self.title("Choose a Template")
        self.configure(bg=BG)
        self.grab_set()
        self.resizable(False, False)
        self.geometry("380x260")

        tk.Label(self, text="Select a template to load:", bg=BG,
                 font=("Arial", 11, "bold")).pack(pady=14)

        self.lb = tk.Listbox(self, font=("Arial", 11), height=8,
                             selectmode="single", activestyle="dotbox")
        for o in options:
            self.lb.insert("end", o)
        self.lb.pack(fill="both", expand=True, padx=14, pady=4)
        self.lb.selection_set(0)

        bf = tk.Frame(self, bg=BG, pady=8)
        bf.pack()
        btn(bf, "Load Selected", self._pick, width=16).pack(side="left", padx=6)
        btn(bf, "Cancel", self.destroy, width=10).pack(side="left", padx=6)

    def _pick(self):
        sel = self.lb.curselection()
        if not sel:
            return
        key = self.lb.get(sel[0])
        self.destroy()
        self.on_pick(key)

# ── Event dialog ───────────────────────────────────────────────────────────────

class EventDialog(tk.Toplevel):
    def __init__(self,parent,on_save,existing=None):
        super().__init__(parent)
        self.on_save=on_save
        self.title("Add / Edit Event")
        self.configure(bg=BG)
        self.grab_set(); self.resizable(False,False)
        self._build()
        self.bind("<Return>", lambda e: self._save())
        if existing:
            self.vars[0].set(existing.get("time",""))
            self.vars[1].set(existing.get("label",existing.get("event","")))
            self.vars[2].set(existing.get("location",""))
            self.vars[3].set(existing.get("poc",""))
            self.vars[4].set(existing.get("attendees",""))
            self.bv.set(existing.get("banner",False))
            self._toggle()
        self.geometry("500x320")

    def _build(self):
        f=tk.Frame(self,bg=BG,padx=16,pady=12); f.pack(fill="both",expand=True)
        labels=["Time  (e.g. 0700-0900):","Event Name / Label:",
                "Location:","POC:","Attendees:"]
        self.vars=[]; self._ents=[]
        for i,l in enumerate(labels):
            tk.Label(f,text=l,bg=BG,font=("Arial",10),
                     anchor="e",width=24).grid(row=i,column=0,sticky="e",pady=4,padx=4)
            v=tk.StringVar()
            e=tk.Entry(f,textvariable=v,width=30,font=("Arial",10))
            e.grid(row=i,column=1,sticky="w",padx=6)
            self.vars.append(v); self._ents.append(e)

        self.bv=tk.BooleanVar()
        tk.Checkbutton(f,text="Gray banner row  (e.g. LUNCH, BREAK, special notice)",
                       variable=self.bv,bg=BG,font=("Arial",10),
                       command=self._toggle).grid(
            row=len(labels),column=0,columnspan=2,sticky="w",pady=8)

        sf=tk.Frame(self,bg=BG,padx=16,pady=8); sf.pack(fill="x")
        btn(sf,"Save Event",self._save).pack(fill="x")

    def _toggle(self):
        st="disabled" if self.bv.get() else "normal"
        for e in self._ents[2:]: e.config(state=st)

    def _save(self):
        if self.bv.get():
            ev={"time":self.vars[0].get().strip(),"label":self.vars[1].get().strip(),"banner":True}
        else:
            ev={"time":self.vars[0].get().strip(),"event":self.vars[1].get().strip(),
                "location":self.vars[2].get().strip(),"poc":self.vars[3].get().strip(),
                "attendees":self.vars[4].get().strip(),"banner":False}
        self.on_save(ev); self.destroy()

if __name__=="__main__":
    splash = SplashScreen()
    splash.mainloop()
