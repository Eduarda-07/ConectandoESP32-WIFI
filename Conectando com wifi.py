import network #módulo de conexão
import socket #módulo de endpoint

wlan = network.WLAN(network.STA_IF) #Create interface wifi
wlan.active(True)
wlan.connect('<aapm>', '<>') #Credenciais de conexão

#criando função para request get
def http_get(url):
    _,_, host, path = url.split('/',,3)
    addr = spcket.getaddrinfo(host,80)[0][-1]
    s = socket.socket()
    s.send(bytes('GET/ %S HTTP/1.0\r\nHost: %s/rn/r/n') %(path, host),'utf-8')
    while True:
        data = s.ecv(100)
        if data:
            print (str(data,'urf-8'), end = '')
        else:
            break
        s.close()
