from sqlalchemy import create_engine, Table, Column, Integer, Numeric, String, MetaData, DateTime, Float, Boolean, select, desc
from sqlalchemy.orm import Session
from datetime import datetime
import pandas as pd
import yfinance as yf
import logging


db_user = 'postgres'
db_password = 'Fehu12345'
db_host = 'localhost'
db_port = '5432'
db_name = 'finanalys'
engine = create_engine(f'postgresql+psycopg2://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}')

metadata = MetaData()

fehu_history = Table('fehu_history', metadata,
    Column('id', Integer, primary_key=True),
    Column('fehu_price', Numeric),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

fehu_rates = Table('fehu_rates', metadata,
    Column('id', Integer, primary_key=True),
    Column('usd', Float),
    Column('eur', Float),
    Column('gbp', Float),
    Column('try_rate', Float),
    Column('krw', Float),
    Column('zar', Float),
    Column('sar', Float),
    Column('rub', Float),
    Column('mxn', Float),
    Column('jpy', Float),
    Column('idr', Float),
    Column('inr', Float),
    Column('cny', Float),
    Column('cad', Float),
    Column('brl', Float),
    Column('aud', Float),
    Column('ars', Float),
    Column('gold', Float),
    Column('byn', Float),
    Column('chf', Float),
    Column('nzd', Float),
    Column('pln', Float),
    Column('sgd', Float),
    Column('ils', Float),
    Column('thb', Float),
    Column('aed', Float),
    Column('jod', Float),
    Column('kwd', Float),
    Column('hkd', Float),
    Column('kyd', Float),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

fehu_rates_bool = Table('fehu_rates_bool', metadata,
    Column('id', Integer, primary_key=True),
    Column('usd', Boolean),
    Column('eur', Boolean),
    Column('gbp', Boolean),
    Column('try_rate', Boolean),
    Column('krw', Boolean),
    Column('zar', Boolean),
    Column('sar', Boolean),
    Column('rub', Boolean),
    Column('mxn', Boolean),
    Column('jpy', Boolean),
    Column('idr', Boolean),
    Column('inr', Boolean),
    Column('cny', Boolean),
    Column('cad', Boolean),
    Column('brl', Boolean),
    Column('aud', Boolean),
    Column('ars', Boolean),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

user_registrations = Table('user_registrations', metadata,
    Column('id', Integer, primary_key=True),
    Column('count', Integer, default=0),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

user_transactions = Table('user_transactions', metadata,
    Column('id', Integer, primary_key=True),
    Column('count', Integer, default=0),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

count_coins = Table('count_coins', metadata,
    Column('id', Integer, primary_key=True),
    Column('count', Integer, default=0),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

count_business_users = Table('count_business_users', metadata,
    Column('id', Integer, primary_key=True),
    Column('count', Integer, default=0),
    Column('recorded_at', DateTime, default=datetime.utcnow)
)

metadata.create_all(engine)

def record_fehu_price_firstly():
    gold_data = yf.Ticker("GC=F")
    gold_price = gold_data.history(period="1d")['Close'].iloc[-1]
    fehu_price = float(gold_price / 28.349523125)
    now = datetime.utcnow()
    with Session(engine) as session:
        new_record = fehu_history.insert().values(fehu_price=fehu_price, recorded_at=now)
        session.execute(new_record)
        session.commit()
    print(f"Recorded fehu price: {fehu_price} at {datetime.utcnow()}")

def get_latest_fehu_price():
    with Session(engine) as session:
        last_price = session.execute(select(fehu_history.c.fehu_price)).all()[-1][0]
        return float(last_price)

def update_fehu_price_again(total_changes):
    last_price = get_latest_fehu_price()
    if last_price is None:
        print("No fehu price found in the database.")
        return
    last_price = float(last_price)
    updated_price = last_price + last_price * total_changes
    now = datetime.utcnow()
    with Session(engine) as session:
        new_record = fehu_history.insert().values(fehu_price=float(updated_price), recorded_at=now)
        session.execute(new_record)
        session.commit()
    print(f"Price fehu updated to: {updated_price} at {now}")

def record_fehu_rates(currency_rates):
    values = {key: value for key, value in currency_rates.items()}
    values["recorded_at"] = datetime.utcnow()
    insert_statement = fehu_rates.insert().values(**values)
    with engine.connect() as connection:
        connection.execute(insert_statement)
        print("Recorded fehu rates")

def get_using_currency():
    with Session(engine) as session:
        latest_rates = session.execute(
            select(
                fehu_rates_bool.c.usd,
                fehu_rates_bool.c.eur,
                fehu_rates_bool.c.gbp,
                fehu_rates_bool.c.try_rate,
                fehu_rates_bool.c.krw,
                fehu_rates_bool.c.zar,
                fehu_rates_bool.c.sar,
                fehu_rates_bool.c.rub,
                fehu_rates_bool.c.mxn,
                fehu_rates_bool.c.jpy,
                fehu_rates_bool.c.idr,
                fehu_rates_bool.c.inr,
                fehu_rates_bool.c.cny,
                fehu_rates_bool.c.cad,
                fehu_rates_bool.c.brl,
                fehu_rates_bool.c.ars,
                fehu_rates_bool.c.aud
            ).order_by(desc(fehu_rates_bool.c.recorded_at)).limit(1)
        ).first()
        return {
            'usd': latest_rates.usd,
            'eur': latest_rates.eur,
            'gbp': latest_rates.gbp,
            'try_rate': latest_rates.try_rate,
            'krw': latest_rates.krw,
            'zar': latest_rates.zar,
            'sar': latest_rates.sar,
            'rub': latest_rates.rub,
            'mxn': latest_rates.mxn,
            'jpy': latest_rates.jpy,
            'idr': latest_rates.idr,
            'inr': latest_rates.inr,
            'cny': latest_rates.cny,
            'cad': latest_rates.cad,
            'brl': latest_rates.brl,
            'ars': latest_rates.ars,
            'aud': latest_rates.aud
        }

def add_registration():
    now = datetime.utcnow()
    with Session(engine) as session:
        new_record = user_registrations.insert().values(count=1, recorded_at=now)
        session.execute(new_record)
        session.commit()
    print(f"Added registration at {now}")

def add_transactions():
    now = datetime.utcnow()
    with Session(engine) as session:
        last_record = session.execute(
            select(user_transactions.c.count).order_by(desc(user_transactions.c.recorded_at)).limit(1)
        ).fetchone()
        new_count = last_record.count + 1
        new_record = user_transactions.insert().values(count=new_count, recorded_at=now)
        session.execute(new_record)
        session.commit()
    print(f"Added transactions at {now}")


def add_coins():
    now = datetime.utcnow()
    with Session(engine) as session:
        last_record = session.execute(
            select(count_coins.c.count).order_by(desc(count_coins.c.recorded_at)).limit(1)
        ).fetchone()
        new_count = last_record.count + 8285
        new_record = count_coins.insert().values(count=new_count, recorded_at=now)
        session.execute(new_record)
        session.commit()
    print(f"Added {new_count} coins at {now}")

def add_business_users():
    now = datetime.utcnow()
    with Session(engine) as session:
        new_record = count_business_users.insert().values(count=1, recorded_at=now)
        session.execute(new_record)
        session.commit()
    print(f"Added business users at {now}")
