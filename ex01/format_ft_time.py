from datetime import  date, datetime

date_1970= datetime(1790, 1, 1, 0, 0, 0)
aujourdhui= datetime.today()

seconde = (aujourdhui - date_1970).total_seconds()
print(f"Seconds since January 1, 1970: {seconde:,.4f} or {seconde:.2e} in scientific notation")
print(date.today().strftime("%b %d %Y"))

