"-----------------------------Перше завдання-------------------------------"

from datetime import datetime

raw_string_date = "13.14.2000"

def get_days_from_today(date:str) -> int:
	"""розраховує кількість днів між заданою датою і поточною датою.

	Args:
		date (str)

	Returns:
		_int_: кількість днів між заданою датою і поточною датою.
	"""
	try:
		if not isinstance(date, str):
			print(f"Вхідне значення не є рядком: {date}")
			return None
		if not date.strip():
			print("Порожній рядок дати.")
			return None
		date_formats = [
			'%Y-%m-%d',      # 2020-10-09
			'%d.%m.%Y',      # 09.10.2020
			'%Y/%m/%d',      # 2020/10/09
			'%d-%m-%Y',      # 09-10-2020
			'%d/%m/%Y',      # 09/10/2020
			'%Y.%m.%d',      # 2020.10.09
			'%B %d, %Y',     # October 9, 2020
			'%d %B %Y',      # 9 October 2020
			'%b %d, %Y',     # Oct 9, 2020
			'%d %b %Y',      # 9 Oct 2020
		]
		for fmt in date_formats:
			try:
				normalize_date = datetime.strptime(date, fmt).date()
				break
			except ValueError:
				normalize_date = None
		if normalize_date is None:
			print(f"Неправильний формат дати: {date}")
			return None
		today = datetime.today().date()
		date_diff = today - normalize_date
		return date_diff.days
	except Exception as e:
		print(f"Невідома помилка: {e}")
		return None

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

	if not (isinstance(min, int) and isinstance(max, int) and isinstance(quantity, int)):
		return []
	if min < 1 or max > 1000 or min >= max:
		return []
	if quantity < 1 or quantity > (max - min + 1):
		return []

	lottery_numbers = sorted(sample(range(min, max + 1), quantity))
	return lottery_numbers

win_siquesn = get_numbers_ticket(1, 1000, 5)
print("Ваші лотерейні числа:", win_siquesn)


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




