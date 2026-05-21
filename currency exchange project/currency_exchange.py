def exchangeable_value(budget, exchange_rate, spread, denomination):
    effective_rate = exchange_rate * (1 + spread / 100)

    exchange_amount = budget /effective_rate

    number_of_bills = int(exchange_amount // denomination)

    return number_of_bills * denomination 
    
print(exchangeable_value(1500, 1.2, 10, 20)) 