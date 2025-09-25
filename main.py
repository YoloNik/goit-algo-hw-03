"-----------------------------Перше завдання-------------------------------"

from datetime import datetime

raw_string_date = '2020-10-09'

def get_days_from_today(date:str) -> int:
	"""розраховує кількість днів між заданою датою і поточною датою.

	Args:
		date (str)

	Returns:
		_int_: кількість днів між заданою датою і поточною датою.
	"""
	normalize_date = datetime.strptime(date, '%Y-%m-%d').date()
	today = datetime.today().date()
	date_diff = today - normalize_date
	return date_diff.days

date_diff = get_days_from_today(raw_string_date)
print(date_diff)

"-----------------------------Друге завдання-------------------------------"

from random import sample

def get_numbers_ticket(min:int, max:int, quantity:int):
	"""generate a list of unique random numbers for lotteries.

	Args:
		min (int): Min value in range
		max (int): Max value in range
		quantity (int): Number of returned numbers

	Returns:
		list: lottery_numbers , list of numbers
	"""
	lottery_numbers = {}

	if min <1 or max >1000:
		return "Invalid min/max range:", lottery_numbers
	elif quantity<1:
		return "Invalid quantity numbers:", lottery_numbers
	else:
		lottery_numbers = list(sample(range(min, max), quantity))
		return "Your loto nubmers:", lottery_numbers

win_siquesn = get_numbers_ticket(1,1000,5)
print("Your loto nubmers:", win_siquesn)


"-----------------------------Третє завдання-------------------------------"
import re
raw_numbers = [
    "067\\t123 4567",
    "(095) 234-5678\\n",
    "+380 44 123 4567",
    "380501234567",
    "    +38(050)123-32-34",
    "     0503451234",
    "(050)8889900",
    "38050-111-22-22",
    "38050 111 22 11   ",
]

def normalize_phone(phone_number:str):
	"""normalize phone number 

	Args:
		phone_number (str): raw phone number

	Returns:
		_type_: cleaned phone number
	"""
	cleaned = re.sub(r'[^\d+]', '', phone_number.strip())

	if cleaned.startswith('+'):
		if cleaned.startswith('+380'):
			return cleaned
		else:
			return cleaned

	if cleaned.startswith('380'): return '+' + cleaned
	return '+38' + cleaned

sanitized_numbers = [normalize_phone(num) for num in raw_numbers]
print("Normalized phone numbers for SMS messaging: ", sanitized_numbers)