from django.shortcuts import render
from . import models
from datetime import datetime, timedelta


def eval_tax(purchase, sells):
    conf = models.Conf.objects.first()
    II = round(conf.II / 100 * sells, 2)
    IS = round(conf.IS / 100 * purchase, 2)
    IRT = round(conf.IRT / 100 * purchase, 2)
    p_reward = sells - purchase
    reward = (sells - purchase) - sum([II, IS, IRT])
    IV = reward * conf.IV  / 100
    EXP = reward * conf.EXP  / 100
    PP = reward * conf.PP  / 100
    Manager = reward * conf.Manager  / 100
    Sellers = reward * conf.Sellers  / 100
    return [purchase, sells, II, IS, IRT, IV, EXP, PP, Manager, Sellers, p_reward]


def eval_incomings(incomings):
    purchase = []
    sell_price = []
    if incomings:
        for incoming in incomings:
            purchase.append(incoming.purchase * incoming.quantity)
            sell_price.append(incoming.sell_price * incoming.quantity)
    return [sum(purchase), sum(sell_price)]


def eval_expenses(expenses):
    expenses_value = []
    if expenses:
        for expense in expenses:
            expenses_value.append(expense.value)
    return sum(expenses_value)

def index(request):
    conf = models.Conf.objects.first()
    output = {'conf': conf,}
    if request.method == 'POST':
        init_date = request.POST['init_date'].split('-')
        final_date = request.POST['final_date'].split('-')
        init_date = datetime(int(init_date[0]), int(init_date[1]), int(init_date[2]))
        final_date = datetime(int(final_date[0]), int(final_date[1]), int(final_date[2]))
        dif = (final_date - init_date).days
        if dif > -1:
            incomings_list = []
            expenses_list = []
            for x in range(0, dif+1):
                incomings = models.incoming.objects.filter(date=init_date+timedelta(days=x))
                expenses = models.Expense.objects.filter(date=init_date+timedelta(days=x))
                incomings_list += incomings
                expenses_list += expenses
            productivity = eval_incomings(incomings_list)
            output['expenses'] = eval_expenses(expenses_list)
            output['init_date'] = init_date.strftime('%Y-%m-%d')
            output['final_date'] = final_date.strftime('%Y-%m-%d')
    else:
        incomings = models.incoming.objects.all()
        output['expenses'] = eval_expenses(models.Expense.objects.all())
        productivity = eval_incomings(incomings)
    taxs = eval_tax(productivity[0], productivity[1])
    for x in range(0, 11):
        output[f'tax{x}'] = taxs[x]
    output['money'] = taxs[10] - output['expenses']
    return render(request, 'stock/index.html', output)