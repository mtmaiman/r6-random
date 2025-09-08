import random
import json
import sys


def read_operators():
    with open('operators.json', 'r') as op_file:
        operators = json.loads(op_file.read())
    return operators

def write_operators(operators):
    for operator, _ in operators['attackers'].items():
        operators['attackers'][operator]['picked'] = False

    for operator, _ in operators['defenders'].items():
        operators['defenders'][operator]['picked'] = False
    
    with open('operators.json', 'w') as op_file:
        op_file.write(json.dumps(operators))
    return True

def pick_random(type, player, operators):
    operator_set = []

    if (type == 'attacker'):
        for operator, metadata in operators['attackers'].items():
            if (player not in metadata):
                return False
            
            if (metadata[player]['unlocked'] and not metadata['picked'] and metadata[player]['recent'] == 0):
                operator_set.append(operator)
            elif (metadata[player]['recent'] == 3):
                operators['attackers'][operator][player]['recent'] = 0
            elif (metadata[player]['recent'] > 0):
                operators['attackers'][operator][player]['recent'] = operators['attackers'][operator][player]['recent'] + 1
        
        picked = operator_set[random.randint(0, len(operator_set) - 1)]
        operators['attackers'][picked]['picked'] = True
        operators['attackers'][picked][player]['recent'] = 1
    else:
        for operator, metadata in operators['defenders'].items():
            if (player not in metadata):
                return False
            
            if (metadata[player]['unlocked'] and not metadata['picked'] and metadata[player]['recent'] == 0):
                operator_set.append(operator)
            elif (metadata[player]['recent'] == 3):
                operators['defenders'][operator][player]['recent'] = 0
            elif (metadata[player]['recent'] > 0):
                operators['defenders'][operator][player]['recent'] = operators['defenders'][operator][player]['recent'] + 1
        
        picked = operator_set[random.randint(0, len(operator_set) - 1)]
        operators['defenders'][picked]['picked'] = True
        operators['defenders'][picked][player]['recent'] = 1

    return picked, operators


def main(arg):
    operators = read_operators()

    if (arg.lower() == 'd'):
        matt_attacker = ''
        jordan_attacker = ''
        matt_defender, operators = pick_random(type = 'defender', player = 'matt', operators = operators)
        jordan_defender, operators = pick_random(type = 'defender', player = 'jordan', operators = operators)
    else:
        matt_defender = ''
        jordan_defender =''
        matt_attacker, operators = pick_random(type = 'attacker', player = 'matt', operators = operators)
        jordan_attacker, operators = pick_random(type = 'attacker', player = 'jordan', operators = operators)
    
    print('M/A = {:<20} M/D = {:<20}\nJ/A = {:<20} J/D = {:<20}'.format(matt_attacker, matt_defender, jordan_attacker, jordan_defender))
    write_operators(operators)

if (__name__ == '__main__'):
    main(sys.argv[1])