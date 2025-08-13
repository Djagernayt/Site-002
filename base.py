import yfinance as yf
import pandas as pd
from BD import record_fehu_rates, update_fehu_price_again, get_latest_fehu_price, get_using_currency, add_registration
from BD import add_transactions, add_coins, add_business_users
import schedule
import time
from datetime import datetime
import time
import warnings
warnings.filterwarnings('ignore', category=FutureWarning)

currencies_fehu = ['EUR=X', 'GBP=X', 'TRY=X', 'KRW=X', 'ZAR=X', 'SAR=X', 'RUB=X', 
                   'MXN=X', 'JPY=X', 'IDR=X', 'INR=X', 'CNY=X', 'CAD=X', 'BRL=X', 'AUD=X', 'ARS=X', 
                   'GC=F', 'BYN=X', 'CHF=X', 'NZD=X', 'PLN=X', 'SGD=X', 'ILS=X', 
                   'THB=X', 'AED=X', 'JOD=X', 'KWD=X', 'HKD=X', 'KYD=X' ]
currencies_usd = ['EUR=X', 'GBP=X', 'TRY=X', 'KRW=X', 'ZAR=X', 'SAR=X', 'RUB=X', 
                  'MXN=X', 'JPY=X', 'IDR=X', 'INR=X', 'CNY=X', 'CAD=X', 'BRL=X', 'AUD=X', 'ARS=X' ]
currencies_eur = ['EURUSD=X', 'EURGBP=X', 'EURTRY=X', 'EURKRW=X', 'EURZAR=X', 'EURSAR=X', 'EURRUB=X',
                  'EURMXN=X', 'EURJPY=X', 'EURIDR=X', 'EURINR=X', 'EURCNY=X', 'EURCAD=X', 'EURBRL=X', 'EURAUD=X', 'EURARS=X']
currencies_gbp = ['GBPUSD=X', 'GBPEUR=X', 'GBPTRY=X', 'GBPKRW=X', 'GBPZAR=X', 'GBPSAR=X', 'GBPRUB=X',
                  'GBPMXN=X', 'GBPJPY=X', 'GBPIDR=X', 'GBPINR=X', 'GBPCNY=X', 'GBPCAD=X', 'GBPBRL=X', 'GBPAUD=X', 'GBPARS=X']
currencies_try = ['TRYUSD=X', 'TRYEUR=X', 'TRYGBP=X', 'TRYZAR=X', 'TRYJPY=X']
currencies_krw = ['KRWUSD=X', 'KRWEUR=X', 'KRWGBP=X', 'KRWZAR=X', 'KRWJPY=X', 'KRWIDR=X', 'KRWINR=X', 
                  'KRWCNY=X', 'KRWCAD=X', 'KRWBRL=X', 'KRWAUD=X']
currencies_zar = ['ZARUSD=X', 'ZAREUR=X', 'ZARGBP=X', 'ZARKRW=X', 'ZARRUB=X', 'ZARMXN=X', 'ZARJPY=X',
                  'ZARIDR=X', 'ZARINR=X', 'ZARCNY=X', 'ZARCAD=X', 'ZARBRL=X', 'ZARAUD=X']
currencies_sar = ['SARUSD=X', 'SAREUR=X', 'SARGBP=X', 'SARJPY=X']
currencies_rub = ['RUBUSD=X', 'RUBEUR=X', 'RUBGBP=X', 'RUBZAR=X', 'RUBJPY=X', 'RUBCNY=X', 'RUBBRL=X', 'RUBAUD=X']
currencies_mxn = ['MXNUSD=X', 'MXNEUR=X', 'MXNGBP=X', 'MXNZAR=X', 'MXNJPY=X', 'MXNCAD=X', 'MXNBRL=X', 'MXNAUD=X']
currencies_jpy = ['JPYUSD=X', 'JPYEUR=X', 'JPYGBP=X', 'JPYTRY=X', 'JPYKRW=X', 'JPYZAR=X', 'JPYSAR=X', 'JPYRUB=X',
                  'JPYMXN=X', 'JPYIDR=X', 'JPYINR=X', 'JPYCNY=X', 'JPYCAD=X', 'JPYBRL=X', 'JPYAUD=X', 'JPYARS=X']
currencies_idr = ['IDRUSD=X', 'IDREUR=X', 'IDRGBP=X', 'IDRKRW=X', 'IDRZAR=X', 'IDRJPY=X', 'IDRINR=X', 'IDRCNY=X',
                  'IDRCAD=X', 'IDRBRL=X', 'IDRAUD=X']
currencies_inr = ['INRUSD=X', 'INREUR=X', 'INRGBP=X', 'INRKRW=X', 'INRZAR=X', 'INRRUB=X','INRJPY=X', 'INRIDR=X', 
                  'INRCNY=X', 'INRCAD=X', 'INRBRL=X', 'INRAUD=X']
currencies_cny = ['CNYUSD=X', 'CNYEUR=X', 'CNYGBP=X', 'CNYKRW=X', 'CNYZAR=X', 'CNYRUB=X', 'CNYJPY=X', 'CNYIDR=X',
                  'CNYINR=X', 'CNYCAD=X', 'CNYBRL=X', 'CNYAUD=X']
currencies_cad = ['CADUSD=X', 'CADEUR=X', 'CADGBP=X', 'CADTRY=X', 'CADKRW=X', 'CADZAR=X', 'CADSAR=X', 'CADRUB=X', 'CADMXN=X', 'CADJPY=X', 'CADIDR=X', 'CADINR=X', 'CADCNY=X', 'CADBRL=X', 'CADAUD=X', 'CADARS=X']
currencies_brl = ['BRLUSD=X', 'BRLEUR=X', 'BRLGBP=X', 'BRLKRW=X', 'BRLZAR=X', 'BRLRUB=X', 'BRLMXN=X', 'BRLJPY=X',
                  'BRLIDR=X', 'BRLINR=X', 'BRLCNY=X', 'BRLAUD=X', 'BRLARS=X']
currencies_aud = ['AUDUSD=X', 'AUDEUR=X', 'AUDGBP=X', 'AUDTRY=X', 'AUDKRW=X', 'AUDZAR=X', 'AUDSAR=X', 'AUDRUB=X',
                  'AUDMXN=X', 'AUDJPY=X', 'AUDIDR=X', 'AUDINR=X', 'AUDCNY=X', 'AUDCAD=X', 'AUDBRL=X', 'AUDARS=X']
currencies_ars = ['ARSUSD=X', 'ARSEUR=X', 'ARSGBP=X', 'ARSJPY=X', 'ARSBRL=X']
products = ['CL=F', 'SI=F', 'GC=F', 'NG=F']

weights = {
    'USD': 0.335607, 'EUR': 0.119496, 'GBP': 0.037802, 'TRY': 0.013529, 'KRW': 0.021013, 
    'ZAR': 0.004969, 'SAR': 0.013592, 'RUB': 0.027528, 'MXN': 0.017980, 'JPY': 0.051977,
    'IDR': 0.016176, 'INR': 0.042545, 'CNY': 0.219392, 'CAD': 0.026224, 'BRL': 0.023551,
    'AUD': 0.020883, 'ARS': 0.007735
}

fehu_rates_dict = {}
changes = {}
weights_products = {'CL': 0.4208, 'SI': 0.0892, 'GC': 0.234, 'NG': 0.2563 }
def changes_currency(currency_ticker, weights):
    total_weighted_change = 0
    for currency in currency_ticker:
        currency_data = yf.Ticker(currency)
        try:
            data = currency_data.history(period="1d", interval="1h")
            if not data.empty and isinstance(data.index, pd.DatetimeIndex):
                rate_last = data['Close'].iloc[-1]
                rate_prelast = data['Close'].iloc[-2]
                change = (rate_last / rate_prelast - 1) * weights[currency[:3]] 
                total_weighted_change += change
            else:
                print(f"Data for {currency} does not have a temporal index or is empty.")
        except IndexError:
            print(f"Insufficient data for {currency}.")
        except Exception as e:
            print(f"Error processing data for {currency}: {e}")
    return total_weighted_change

def changes_products(products_ticker, weights):
    total_weighted_change = 0
    for product in products_ticker:
        product_data = yf.Ticker(product)
        try:
            rate_last = product_data.history(period="1d", interval="1h")['Close'].iloc[-1]
            rate_prelast = product_data.history(period="1d", interval="1h")['Close'].iloc[-2]
            change = (rate_last / rate_prelast - 1) * weights[product[:2]]
            print(change)
            total_weighted_change += change
        except IndexError:
            print(f"Error: Data not available for {product}")
    print(f'Total weighted change: {total_weighted_change}')
    return total_weighted_change

def calculate_fehu_rates(latest_fehu_price, currency_exchange_rates):
    fehu_rates = {currency: latest_fehu_price / rate for currency, rate in currency_exchange_rates.items()}
    return fehu_rates

def curs_fehu_other_currencies(currency_ticker):
    fehu = get_latest_fehu_price()
    if not fehu:
        print("No latest fehu price available.")
        return
    fehu_rates_dict['usd'] = float(fehu)
    for currency in currency_ticker:
        try:
            currency_data = yf.Ticker(currency)
            curs = currency_data.history(period="1d", interval="1h")['Close'].iloc[-1]
            if currency == 'TRY=X':
                currency = 'TRY_RATE'
                fehu_rate = float(fehu) * curs
                fehu_rates_dict[currency.lower()] = float(fehu_rate)
            elif currency == 'GC=F':
                currency = 'GOLD'
                fehu_rate =  curs / float(fehu) / 31.1 # to grams
                print(fehu_rate)
                fehu_rates_dict[currency.lower()] = float(fehu_rate)
                print(fehu_rates_dict)
            else:
                fehu_rate = float(fehu) * curs
                fehu_rates_dict[currency[:3].lower()] = float(fehu_rate)
        except Exception as e:
            print(f"Error retrieving data for {currency}: {e}")

def analyse_currencies_and_products():
    using_currency = get_using_currency()
    for key, value in using_currency.items():
            if value == False:
                weights[key.upper()] = 0
    for currency_group, ticker_list in {
        'usd': currencies_usd, 'eur': currencies_eur, 'gbp': currencies_gbp, 'try': currencies_try, 
        'krw': currencies_krw, 'zar': currencies_zar, 'sar': currencies_sar, 'rub': currencies_rub, 
        'mxn': currencies_mxn, 'jpy': currencies_jpy, 'idr': currencies_idr, 'inr': currencies_inr, 
        'cny': currencies_cny, 'cad': currencies_cad, 'brl': currencies_brl, 'aud': currencies_aud, 
        'ars': currencies_ars}.items():
        changes[currency_group] = changes_currency(ticker_list, weights)
    total_change = sum(changes.values())
    total_change_products = changes_products(products, weights_products)
    total_change = total_change_products + total_change
    update_fehu_price_again(total_change)
    curs_fehu_other_currencies(currencies_fehu)
    record_fehu_rates(fehu_rates_dict)

def everyday_job():
    try:
        add_registration()
        add_business_users()
        analyse_currencies_and_products()
        add_transactions()
        add_coins()
    except Exception as e:
        print(f"Error occurred: {e}")

def job():
    try:
        analyse_currencies_and_products()
        add_transactions()
        add_coins()
    except Exception as e:
        print(f"Error occurred: {e}")

schedule.every().monday.at("08:00").do(job)
schedule.every().monday.at("09:00").do(everyday_job)
schedule.every().monday.at("10:00").do(job)
schedule.every().monday.at("11:00").do(job)
schedule.every().monday.at("12:00").do(job)
schedule.every().monday.at("13:00").do(job)
schedule.every().monday.at("14:00").do(job)
schedule.every().monday.at("15:00").do(job)
schedule.every().monday.at("16:00").do(job)
schedule.every().monday.at("17:00").do(job)
schedule.every().monday.at("18:00").do(job)
schedule.every().monday.at("19:00").do(job)
schedule.every().monday.at("20:00").do(job)
schedule.every().monday.at("21:00").do(job)
schedule.every().monday.at("22:00").do(job)
schedule.every().monday.at("23:00").do(job)
schedule.every().tuesday.at("00:00").do(job)
schedule.every().tuesday.at("01:00").do(job)
schedule.every().tuesday.at("02:00").do(job)
schedule.every().tuesday.at("03:00").do(job)
schedule.every().tuesday.at("04:00").do(job)
schedule.every().tuesday.at("05:00").do(job)
schedule.every().tuesday.at("06:00").do(job)
schedule.every().tuesday.at("07:00").do(job)
schedule.every().tuesday.at("08:00").do(job)
schedule.every().tuesday.at("09:00").do(everyday_job)
schedule.every().tuesday.at("10:00").do(job)
schedule.every().tuesday.at("11:00").do(job)
schedule.every().tuesday.at("12:00").do(job)
schedule.every().tuesday.at("13:00").do(job)
schedule.every().tuesday.at("14:00").do(job)
schedule.every().tuesday.at("15:00").do(job)
schedule.every().tuesday.at("16:00").do(job)
schedule.every().tuesday.at("17:00").do(job)
schedule.every().tuesday.at("18:00").do(job)
schedule.every().tuesday.at("19:00").do(job)
schedule.every().tuesday.at("20:00").do(job)
schedule.every().tuesday.at("21:00").do(job)
schedule.every().tuesday.at("22:00").do(job)
schedule.every().tuesday.at("23:00").do(job)
schedule.every().wednesday.at("00:00").do(job)
schedule.every().wednesday.at("01:00").do(job)
schedule.every().wednesday.at("02:00").do(job)
schedule.every().wednesday.at("03:00").do(job)
schedule.every().wednesday.at("04:00").do(job)
schedule.every().wednesday.at("05:00").do(job)
schedule.every().wednesday.at("06:00").do(job)
schedule.every().wednesday.at("07:00").do(job)
schedule.every().wednesday.at("08:00").do(job)
schedule.every().wednesday.at("09:00").do(everyday_job)
schedule.every().wednesday.at("10:00").do(job)
schedule.every().wednesday.at("11:00").do(job)
schedule.every().wednesday.at("12:00").do(job)
schedule.every().wednesday.at("13:00").do(job)
schedule.every().wednesday.at("14:00").do(job)
schedule.every().wednesday.at("15:00").do(job)
schedule.every().wednesday.at("16:00").do(job)
schedule.every().wednesday.at("17:00").do(job)
schedule.every().wednesday.at("18:00").do(job)
schedule.every().wednesday.at("19:00").do(job)
schedule.every().wednesday.at("20:00").do(job)
schedule.every().wednesday.at("21:00").do(job)
schedule.every().wednesday.at("22:00").do(job)
schedule.every().wednesday.at("23:00").do(job)
schedule.every().thursday.at("00:00").do(job)
schedule.every().thursday.at("01:00").do(job)
schedule.every().thursday.at("02:00").do(job)
schedule.every().thursday.at("03:00").do(job)
schedule.every().thursday.at("04:00").do(job)
schedule.every().thursday.at("05:00").do(job)
schedule.every().thursday.at("06:00").do(job)
schedule.every().thursday.at("07:00").do(job)
schedule.every().thursday.at("08:00").do(job)
schedule.every().thursday.at("09:00").do(everyday_job)
schedule.every().thursday.at("10:00").do(job)
schedule.every().thursday.at("11:00").do(job)
schedule.every().thursday.at("12:00").do(job)
schedule.every().thursday.at("13:00").do(job)
schedule.every().thursday.at("14:00").do(job)
schedule.every().thursday.at("15:00").do(job)
schedule.every().thursday.at("16:00").do(job)
schedule.every().thursday.at("17:00").do(job)
schedule.every().thursday.at("18:00").do(job)
schedule.every().thursday.at("19:00").do(job)
schedule.every().thursday.at("20:00").do(job)
schedule.every().thursday.at("21:00").do(job)
schedule.every().thursday.at("22:00").do(job)
schedule.every().thursday.at("23:00").do(job)
schedule.every().friday.at("00:00").do(job)
schedule.every().friday.at("01:00").do(job)
schedule.every().friday.at("02:00").do(job)
schedule.every().friday.at("03:00").do(job)
schedule.every().friday.at("04:00").do(job)
schedule.every().friday.at("05:00").do(job)
schedule.every().friday.at("06:00").do(job)
schedule.every().friday.at("07:00").do(job)
schedule.every().friday.at("08:00").do(job)
schedule.every().friday.at("09:00").do(everyday_job)
schedule.every().friday.at("10:00").do(job)
schedule.every().friday.at("11:00").do(job)
schedule.every().friday.at("12:00").do(job)
schedule.every().friday.at("13:00").do(job)
schedule.every().friday.at("14:00").do(job)
schedule.every().friday.at("15:00").do(job)
schedule.every().friday.at("16:00").do(job)
schedule.every().friday.at("17:00").do(job)
schedule.every().friday.at("18:00").do(job)
schedule.every().friday.at("19:00").do(job)
schedule.every().friday.at("20:00").do(job)
schedule.every().friday.at("21:00").do(job)

schedule.every().saturday.at("12:00").do(everyday_job)
schedule.every().saturday.at("00:00").do(job)

schedule.every().sunday.at("12:00").do(everyday_job)
schedule.every().sunday.at("00:00").do(job)

while True:
    schedule.run_pending()
    time.sleep(1)
