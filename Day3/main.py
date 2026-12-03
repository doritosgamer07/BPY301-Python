import utils
from utils import tidy_name
import datetime as dt

print(utils.to_usd(42))
print(utils.tidy_name(" penang "))

print(utils.to_usd(100))
print(tidy_name("ipoh"))
print(dt.date(2026, 10, 5))